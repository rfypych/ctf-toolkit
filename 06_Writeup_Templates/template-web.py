#!/usr/bin/env python3
"""Template solve CTF kategori web berbasis requests.

Satu sesi dipakai dari awal sampai akhir supaya cookie dan state
tidak hilang di tengah eksploitasi.
"""
import re
import requests

BASE = "http://target.ctf.example"


def main():
    s = requests.Session()

    # TODO: login bila perlu
    # s.post(BASE + "/login", data={"username": "user", "password": "pass"})

    # TODO: kirim payload ke endpoint yang rentan
    r = s.get(BASE + "/endpoint", params={"q": "payload"})
    print(r.status_code, r.text[:500])

    # Ekstrak flag dari respons
    m = re.search(r"flag\{[^}]+\}", r.text)
    if m:
        print("FLAG:", m.group(0))


if __name__ == "__main__":
    main()
