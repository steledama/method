---
cycle: runtime
---

# The group site serves health and finance views without authentication

Date: 2026-12-08 · Source: forwarded by the `nixos` session at the
custodian's request; `nixos` task «Autenticazione del sito di gruppo», wait
`w7` on this canon, not read from here.

## Case

**Situation.** The home group site (port 8002 on the coordinator host) serves
every member's views, `salute` and `economia` included, without
authentication to every device on the home LAN and VPN. The private-network
boundary protects from outside, not from devices already inside (children's
PCs, a guest on the Wi-Fi). The coordinator is moving from `deck` to the new
mini PC `luna`.

**Boundary.** Canon `view-publishing`, «Service on the private networks»,
which asked only to declare the exposure; `o3/view/serve.py`.

**Request.** Password read from a file, `/_status` usable by the
coordinator's checks, TLS because a password over plain HTTP crosses the LAN
in clear, and a rule for when a site must be authenticated. `nixos` already
runs `tuios-web` with TLS and a password file, as a local precedent.

**Applied in the canon (2026-12-08).** `serve.py` gains `--password-file`
(HTTP Basic on every route, `/_status` included), `--tls-cert`/`--tls-key`,
and refuses a password on a non-loopback address without TLS;
[view-publishing](../kb/view-publishing.md), «Authentication», states the
rule: a site with more than one member or with sensitive views is
authenticated on the private networks too. Tests in `tests/test_serve.py`.

**Open.** The home reads a remote member behind a password as not reached:
no remote member is protected today. Single password per site; access by
person is not a declared need. The host side (unit, secret, certificate)
stays in `nixos`.
