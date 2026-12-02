#!/usr/bin/env python3
"""Template solve CTF berbasis pwntools (pwn dan reverse).

Ganti HOST, PORT, dan nama binary. Jalankan lokal dulu dengan argumen
LOCAL, baru ke remote tanpa argumen.
"""
from pwn import *

HOST = "host.ctf.example"
PORT = 31337
BINARY = "./chall"

context.binary = elf = ELF(BINARY)
context.log_level = "info"


def start():
    if args.LOCAL:
        return process(BINARY)
    return remote(HOST, PORT)


def main():
    io = start()

    # TODO: kirim payload sesuai hasil analisis
    payload = b"A" * 64
    io.sendline(payload)

    io.interactive()


if __name__ == "__main__":
    main()
