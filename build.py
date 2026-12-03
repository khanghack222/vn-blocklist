#!/usr/bin/env python3
import glob
import os
import re
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
LISTS_DIR = os.path.join(ROOT, "lists")
FORMATS_DIR = os.path.join(ROOT, "formats")
DOMAIN_RE = re.compile(r"^(?:[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\.)+[a-z]{2,63}$")


def load_domains() -> list[str]:
    domains: set[str] = set()
    for path in sorted(glob.glob(os.path.join(LISTS_DIR, "*.txt"))):
        with open(path, "r", encoding="utf-8") as f:
            for lineno, raw in enumerate(f, start=1):
                line = raw.split("#", 1)[0].strip().lower()
                if not line:
                    continue
                if not DOMAIN_RE.match(line):
                    raise ValueError(f"Invalid domain in {os.path.basename(path)}:{lineno}: {line}")
                domains.add(line)
    return sorted(domains)


def main() -> int:
    check_only = "--check" in sys.argv
    domains = load_domains()
    os.makedirs(FORMATS_DIR, exist_ok=True)

    outputs = {
        "domains.txt": "\n".join(domains) + "\n",
        "hosts.txt": "\n".join(f"0.0.0.0 {d}" for d in domains) + "\n",
        "dnsmasq.conf": "\n".join(f"local=/{d}/" for d in domains) + "\n",
        "adguard.txt": "\n".join(f"||{d}^" for d in domains) + "\n",
    }

    for name, content in outputs.items():
        path = os.path.join(FORMATS_DIR, name)
        if check_only:
            if not os.path.exists(path) or open(path, "r", encoding="utf-8").read() != content:
                print(f"OUTDATED: {path}", file=sys.stderr)
                return 1
        else:
            with open(path, "w", encoding="utf-8") as f:
                f.write(content)

    print(f"OK: {len(domains)} unique domains across {len(outputs)} formats.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
