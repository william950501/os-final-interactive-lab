# -*- coding: utf-8 -*-
"""Download every official URL in manifest.json and compare sha256 with the local copy.

Run:  PYTHONIOENCODING=utf-8 python theme_assets/_meta/verify_sources.py
Writes _meta/verify_report.txt. Network: Steam CDN + media1.tenor.com only.
"""
import hashlib
import json
import os
import sys
import urllib.error
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)


def fetch_hash(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (asset integrity check)"})
    h = hashlib.sha256()
    n = 0
    with urllib.request.urlopen(req, timeout=60) as r:
        while True:
            b = r.read(1 << 16)
            if not b:
                break
            h.update(b)
            n += len(b)
    return h.hexdigest(), n


def main():
    with open(os.path.join(HERE, "manifest.json"), encoding="utf-8") as f:
        m = json.load(f)
    lines, ok, bad, err = [], 0, 0, 0
    for e in m["official"]:
        try:
            dh, dn = fetch_hash(e["url"])
            if dh == e["sha256"]:
                ok += 1
                lines.append("OK    %s  %d bytes" % (e["path"], dn))
            else:
                bad += 1
                lines.append("DIFF  %s  local=%s remote=%s  local_bytes=%d remote_bytes=%d  url=%s" % (
                    e["path"], e["sha256"][:16], dh[:16], e["bytes"], dn, e["url"]))
        except Exception as ex:
            err += 1
            lines.append("ERROR %s  %s  url=%s" % (e["path"], ex, e["url"]))
        print(lines[-1].split("  ")[0], e["path"], flush=True)
    summary = ["official entries: %d   OK(byte-identical): %d   DIFF: %d   ERROR: %d" % (
        len(m["official"]), ok, bad, err), ""]
    with open(os.path.join(HERE, "verify_report.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(summary + lines) + "\n")
    print(summary[0])
    return 0 if bad == 0 and err == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
