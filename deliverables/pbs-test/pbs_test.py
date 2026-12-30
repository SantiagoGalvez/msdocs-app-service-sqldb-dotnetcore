"""PBS PartnerHUB connection test (read only).

Credentials come from environment variables, never from this file:
    PBS_USER, PBS_PASS, PBS_SERIAL (default 2004.QA for testing)

Usage:
    python pbs_test.py                 # list available operations + try EmployeeGet
    python pbs_test.py VehicleGet      # try another request by name
"""
import json
import os
import sys
import urllib.error
import urllib.request
import base64

BASE = os.environ.get("PBS_BASE", "https://partnerhub.pbsdealers.com")
USER = os.environ.get("PBS_USER")
PASS = os.environ.get("PBS_PASS")
SERIAL = os.environ.get("PBS_SERIAL", "2004.QA")


def call(method, path, body=None, auth=True):
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(BASE + path, data=data, method=method)
    req.add_header("Accept", "application/json")
    if data:
        req.add_header("Content-Type", "application/json")
    if auth:
        token = base64.b64encode(f"{USER}:{PASS}".encode()).decode()
        req.add_header("Authorization", "Basic " + token)
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return r.status, r.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode("utf-8", "replace")


def main():
    if not USER or not PASS:
        sys.exit("Set PBS_USER and PBS_PASS environment variables first.")
    op = sys.argv[1] if len(sys.argv) > 1 else "EmployeeGet"

    print(f"1) Site reachable? GET {BASE}/")
    status, _ = call("GET", "/", auth=False)
    print(f"   HTTP {status}")

    print(f"2) List of operations: GET {BASE}/metadata")
    status, text = call("GET", "/metadata", auth=True)
    print(f"   HTTP {status}")
    if status == 200:
        ops = sorted({w for w in text.replace('"', " ").replace("<", " ").replace(">", " ").split()
                      if w.endswith(("Get", "Change", "Post")) and w[0].isupper() and w.isalnum()})
        print("   Operations found:", ", ".join(ops) or "(none parsed - open the URL in a browser)")

    print(f"3) Test request: POST {BASE}/json/reply/{op}  (SerialNumber={SERIAL})")
    status, text = call("POST", f"/json/reply/{op}", {"SerialNumber": SERIAL})
    print(f"   HTTP {status}")
    print("   " + text[:1500].replace("\n", "\n   "))
    if status == 401:
        print("   -> Login rejected: check username/password.")
    elif status == 403:
        print("   -> Logged in but not allowed: check the Serial Number / access rights with PBS.")
    elif status == 404:
        print("   -> Request name not found: pick one from the operations list in step 2.")


if __name__ == "__main__":
    main()
