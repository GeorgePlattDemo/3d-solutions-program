# Critical Fit Alcove · Local research kit v1

Use a disposable Linux x86-64 computer with Docker Engine, Compose v2, Python 3 and port 8080 free. The kit includes the System and Store Zero images, three synthetic job requests and a check script. No provider key or machine connection is needed. Use synthetic data only.

Download both release assets into an empty directory. Check the ZIP before extracting it.

    sha256sum -c Scan-to-Build-Container-Kit.zip.sha256
    unzip Scan-to-Build-Container-Kit.zip
    sha256sum -c SHA256SUMS
    docker load -i stb-images.tar
    docker compose up -d --wait
    python3 verify.py

Expect two pine estimates at $376.27 and a cherry refusal. The script inspects the submitted marks and checks supplier answers. These are software controls. The floor correction remains unresolved.

Open http://127.0.0.1:8080 in a fresh private browser window. Choose New User and continue manually. Use the alcove project. Ask what the estimate covers before assuming the unit will sit level.

## End or reset a trial

Run `docker compose down` and close all private windows for that browser profile. Restart with `docker compose up -d --wait`, run `python3 verify.py` and use a fresh browser profile. There are no persistent application volumes. This does not erase exports or browser downloads.

## Scope

SOURCES identifies the source revisions and runtime. System and Store share an internal network with no published ports. A third container reuses the System image as a TCP forwarder from 127.0.0.1:8080 to System only. This entry service also joins an ordinary Docker bridge, so the entire environment is not air-gapped. The browser runs outside that network. Keep the test host separate from sensitive systems. This is an evaluation package with no security certification, live AI, physical production authority or independent agent results.
