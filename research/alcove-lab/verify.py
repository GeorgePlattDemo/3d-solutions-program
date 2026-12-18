"""Replay synthetic requests against the local lab, without proxies or redirects."""
import json
from pathlib import Path
from urllib.request import build_opener, ProxyHandler, HTTPRedirectHandler, Request


class LocalOnly(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        if not newurl.startswith(base) or req.get_method() != "GET":
            raise RuntimeError("Unexpected redirect")
        return super().redirect_request(req, fp, code, msg, headers, newurl)


client = build_opener(ProxyHandler({}), LocalOnly())
base = "http://127.0.0.1:8080/"
with client.open(base, timeout=15) as response:
    if response.status != 200:
        raise RuntimeError("System unavailable")
cases = json.loads(Path(__file__).with_name("requests.json").read_text())
if len(cases) != 3:
    raise ValueError("Expected three requests")
for request, species, height in zip(cases, ("pine", "pine", "cherry"), (65, 66, 66)):
    definition = request["payload"]["definition"]
    boards = [p for p in definition["componentPrograms"] if p["componentId"].startswith("ALCOVE-UPRIGHT-")]
    if definition["materialDemand"]["species"] != species or len(boards) != 4 or any(
        [f["xIn"] for f in b["features"]] != [12, 24, 36, 45, height] for b in boards
    ):
        raise ValueError("Unexpected input geometry or species")
    job = Request(base + "api/store-zero/job", data=json.dumps(request).encode(),
                  headers={"Content-Type": "application/json"})
    with client.open(job, timeout=30) as response:
        answer = json.load(response)["storeAnswer"]
    actual = (answer["status"], answer.get("Q"), answer["reasonCodes"])
    expected = (("SUPPORTABLE", 376.27, []) if species == "pine"
                else ("REFUSED", None, ["NO_MATCHING_BOARD_OFFERING"]))
    if actual != expected:
        raise RuntimeError((species, height, actual))
    print("PASS", species, height, actual)
