#!/usr/bin/env python3
"""Template solve CTF kategori crypto.

Library yang paling sering dipakai sudah diimpor. Isi bagian serangan
sesuai kelemahan skemanya, jangan menebak tanpa bukti dari data.
"""
from Crypto.Util.number import long_to_bytes, bytes_to_long, inverse, GCD


def main():
    # TODO: isi nilai yang diketahui dari challenge
    n = 0
    e = 0
    c = 0

    # Contoh pola RSA e kecil tanpa padding: akar pangkat e dari c
    # m = gmpy2.iroot(c, e)[0]
    # print(long_to_bytes(m))

    raise SystemExit("Isi dulu nilai dan serangan yang sesuai")


if __name__ == "__main__":
    main()
