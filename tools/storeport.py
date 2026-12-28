"""Program-owned StorePort 2.1 reference checks. Only launch disposable local yards."""
import copy
from fractions import Fraction
import hashlib
import json
import os
from pathlib import Path
import sqlite3
import subprocess
import sys
import tempfile
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
SPEC = 'docs/contracts/storeport-v2/openapi.yaml'
PINS = {
    'docs/DEFINITIONS.md': '99918a92e934b610db2d860f23b547e1f0023a9a24826a791947c62280c80b2a',
    'docs/contracts/GOVERNANCE.md': '6b0ddfbb06c303edd52f3e71eb2d50a944c5a89d82117ac25fbe5b5fa1f6664f',
    SPEC: '6a23141f9e1782cca759911aafa1eb45449f9f503ea67cd55d72c9f34f5028e9',
}


def require(condition, name):
    if not condition:
        raise ValueError(name)


def verify(root=ROOT):
    for path, digest in PINS.items():
        require(hashlib.sha256((root / path).read_bytes()).hexdigest() == digest, path)


def cents(value):
    # Parse the transmitted decimal value without rounding a binary product.
    amount = Fraction(str(value)) * 100
    require(amount.denominator == 1 and 0 <= amount <= 2**53 - 1, 'invalid USD cents')
    return int(amount)


def reconcile(answer):
    total = 0
    for line in answer['lines']:
        amount = cents(line['lineTotalUsd'])
        require(Fraction(str(line['qty'])) * cents(line['unitPriceUsd']) == amount, 'line extension')
        total += amount
    require(total == cents(answer['totalUsd']), 'answer total')
    return total


def check_prices(name, value):
    if name == 'NodeReply':
        prices = {}
        for answer in value['answers']:
            if answer['status'] == 'SUPPORTABLE':
                key = (answer['jobId'], answer['revisionId'])
                require(key not in prices, 'ambiguous priced answer')
                prices[key] = reconcile(answer)
        for offer in value['offers']:
            key = (offer['packageId'], offer['revisionId'])
            require(prices.get(key) == offer['totalCents'], 'offer price')
    elif name == 'Receipt':
        require(reconcile(value) == value['offer']['totalCents'], 'receipt price')
    elif name in ('Answer', 'Priced') and value['status'] == 'SUPPORTABLE':
        reconcile(value)


def price_checks(check):
    pin = 'sha256:' + 'a' * 64
    line = dict(sku='EXAMPLE', qty=1, unitPriceUsd=100, lineTotalUsd=100)
    answer = dict(contractVersion='store-answer-v1', jobId='example', revisionId='r1',
                  catalogHash=pin, stockHash=pin, envelopeHash=pin, priceBasis='MODELED',
                  evaluatedAt='2026-12-27T12:00:00Z', notes=[], status='SUPPORTABLE',
                  lines=[line], totalUsd=100)
    check('Priced', answer)
    for bad in [dict(answer, totalUsd=1), dict(answer, lines=[dict(line, qty=2)]),
                dict(answer, lines=[dict(line, unitPriceUsd=99.999)])]:
        try:
            check('Priced', bad)
        except ValueError:
            continue
        raise ValueError('inconsistent price passed')


def contract():
    import yaml
    from jsonschema import Draft202012Validator, FormatChecker
    from openapi_spec_validator import validate
    spec = yaml.safe_load((ROOT / SPEC).read_text())
    require(spec['info']['version'] == '2.1.0', 'unapproved StorePort release')
    validate(spec)
    schemas = spec['components']['schemas']
    def check(name, value):
        schema = {'components': spec['components'], '$ref': '#/components/schemas/' + name}
        Draft202012Validator(schema, format_checker=FormatChecker()).validate(value)
        check_prices(name, value)
    return check, schemas['Disclosure']['example']


def negative_checks(check, example):
    from jsonschema import ValidationError
    for patch in [{'privateHome': 'withheld'}, {'operations': None}, {'grade': {}},
                  {'geometry': {}}, {'laborScope': {'requested': []}}, {'exclusions': [1]}]:
        bad = copy.deepcopy(example)
        bad['packages'][0]['definition'].update(patch)
        try:
            check('Disclosure', bad)
        except ValidationError:
            continue
        raise ValueError('malformed disclosure passed')
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        for path in PINS:
            dest = root / path
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_bytes((ROOT / path).read_bytes())
        for path in PINS:
            dest = root / path
            original = dest.read_bytes()
            for data in [None, original + b' drift', original.replace(b'2.1.0', b'9.9.9')]:
                if data == original:
                    continue
                dest.unlink(missing_ok=True)
                if data is not None:
                    dest.write_bytes(data)
                try:
                    verify(root)
                except (FileNotFoundError, ValueError):
                    continue
                raise ValueError('unapproved change passed')
            dest.write_bytes(original)
    print('Rejected malformed disclosure, removed requirements, drift and unauthorized release')


def exercise(store, check, example, node, cents):
    config = json.loads((store / '21-interoperability/store.json').read_text())
    config['location'] = node
    if node == 'YARD-B':
        config['publication'] = {'terms': {'E01': 'included'}}
    with tempfile.TemporaryDirectory() as tmp:
        cfg = Path(tmp) / 'yard.json'
        cfg.write_text(json.dumps(config))
        env = dict(os.environ, YARD_JSON='1', PORT='0', YARD_HOME=tmp, YARD_NODE_ID=node)
        proc = subprocess.Popen(['node', '36-api/server.mjs', str(cfg)], cwd=store, env=env,
                                stdout=subprocess.PIPE, text=True)
        try:
            base = json.loads(proc.stdout.readline())['base']
            require(base.startswith('http://127.0.0.1:'), 'local fixtures only')
            def call(route, response, body=None, request=None):
                if request:
                    check(request, body)
                raw = json.dumps(body, separators=(',', ':')).encode() if body else None
                req = Request(base + '/v1/store-' + route, data=raw, headers={
                    'Content-Type': 'application/json', 'Authorization': 'Bearer ' + 'a' * 64})
                with urlopen(req, timeout=15) as result:
                    value = json.load(result)
                check(response, value)
                return value
            status = call('node', 'Node')
            reply = call('answer', 'NodeReply', example, 'Disclosure')
            offer, = reply['offers']
            answer, = reply['answers']
            pkg, = example['packages']
            require(status['nodeId'] == reply['nodeId'] == offer['nodeId'] == node, 'supplier')
            require(offer['totalCents'] == cents and answer['totalUsd'] == cents / 100, 'yard arithmetic')
            require(reply['revisions'] == [offer['approvalRevision']] and answer['lines'][0]['sku'] == 'SPF-2X4-8', 'stock and revision')
            changed = copy.deepcopy(example)
            changed['packages'][0]['definition']['grade'] = 'select'
            denied = call('answer', 'NodeReply', changed, 'Disclosure')
            require(not denied['offers'] and denied['answers'][0]['status'] == 'REFUSED', 'no substitution')
            decision = dict(schema='store-accept-v2', package=pkg, offer=offer, consent=True,
                            approvalRevision=offer['approvalRevision'], previewExpiresAt=offer['expiresAt'])
            def accept(body):
                return call('accept', 'Decision', body, 'Acceptance')
            refused = accept(dict(decision, offer=dict(offer, totalCents=cents+1)))
            require('refuseCode' in refused and 'receiptId' not in refused, 'changed terms')
            missing = accept(dict(decision, lookupOnly=True))
            require(missing['status'] == 'UNRESOLVED', 'lookup cannot create')
            db = sqlite3.connect(Path(tmp) / (node + '.sqlite'))
            require(db.execute('SELECT count(*) FROM jobs').fetchone()[0] == 0, 'refusal created a job')
            if node == 'YARD-B':
                receipt = accept(decision)
                check('Receipt', receipt)
                require(receipt == accept(decision) == accept(dict(decision, lookupOnly=True)), 'replay')
                require(receipt['offer'] == offer and receipt['jobId'] == pkg['packageId'] and
                        receipt['revisionId'] == pkg['revisionId'] and 'state=RESERVED' in receipt['notes'], 'attribution')
                job, = [json.loads(row[0]) for row in db.execute('SELECT data FROM jobs')]
                require(job['binding']['definition'] == pkg['definition'] and job['state'] == 'RESERVED', 'scope')
                parts = job['input']['inquiry']['demand']['parts']
                require([(p['lengthIn'], p['features'][0]['xIn']) for p in parts] == [(16,8),(16,8)], 'geometry')
            settings = json.loads(db.execute('SELECT data FROM settings').fetchone()[0])
            require(sum(row['allocated'] for row in settings['rows']) == int(node == 'YARD-B'), 'allocation')
            db.close()
            print(node, cents, 'verified live answer, refusal, occupancy and release hold')
        finally:
            proc.terminate()
            proc.wait(timeout=10)


if __name__ == '__main__':
    verify()
    if '--pins-only' not in sys.argv:
        check, example = contract()
        check('Disclosure', example)
        negative_checks(check, example)
        price_checks(check)
        if '--store' in sys.argv:
            store = Path(sys.argv[sys.argv.index('--store')+1]).resolve()
            for name, price in [('YARD-A', 1431), ('YARD-B', 1381)]:
                exercise(store, check, example, name, price)
        if '--captures' in sys.argv:
            rows = Path(sys.argv[sys.argv.index('--captures')+1]).read_text().splitlines()
            seen = set()
            for row in rows:
                kind, value = json.loads(row)
                check(kind, value)
                seen.add(kind)
            require({'Disclosure','NodeReply','Acceptance','Receipt'} <= seen, 'incomplete HTTP captures')
            print(len(rows), 'User-1 HTTP payloads passed')
