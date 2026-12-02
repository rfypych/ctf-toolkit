# Cheatsheet Umum

## Encoding yang wajib dikenali

- Base64: alfabet A-Z, a-z, 0-9, `+`, `/`, diakhiri `=` sebagai padding. Base32 memakai huruf besar dan angka 2 sampai 7. Hex memakai 0-9 dan a-f, panjang selalu genap.
- URL encoding: `%XX` per byte. HTML entity: `&#xXX;` atau `&#NNN;`.
- ROT13 dan Caesar: geser alfabet, coba semua 25 pergeseran untuk Caesar.
- Dekode berlapis itu umum di challenge misc: hasil dekode yang masih terlihat seperti encoding lain berarti lanjutkan satu lapis lagi.
- CyberChef adalah tool utama untuk rantai encoding, dengan resep yang bisa disimpan.

## Linux CLI yang sering dipakai saat lomba

- Cari flag di banyak file: `grep -r "flag{" .` dan variasikan format flag event-nya.
- Cari file yang diubah terbaru: `find . -type f -mmin -60`.
- Perbandingan dua file: `diff`, `cmp`, dan `xxd` untuk level byte.
- Kompresi berlapis: `file` berulang sesudah tiap ekstraksi, karena arsip di dalam arsip adalah pola klasik.
- `nc <host> <port>` untuk layanan remote, `ncat --ssl` bila diminta.

## Python cepat

- Baca dan tulis byte: `open('f','rb').read()`, perhatikan beda `bytes` dan `str`.
- Konversi: `bytes.fromhex()`, `int.to_bytes()`, `binascii`, dan modul `base64`.
- Interaksi layanan: pwntools `remote()` lebih stabil daripada netcat manual untuk solve yang perlu parsing respons.

## Daftar tools per kategori

| Kategori | Tools |
| --- | --- |
| Web | Burp Suite, ffuf, sqlmap, dirsearch |
| Pwn | pwntools, Ghidra, pwndbg, ROPgadget, one_gadget |
| Reverse | Ghidra, jadx untuk APK, dnSpy untuk .NET |
| Crypto | SageMath, RsaCtfTool, hashcat, John the Ripper, CyberChef |
| Forensik | Volatility 3, Wireshark, Autopsy, exiftool, binwalk, Audacity |
| Stego | steghide, zsteg, StegOnline, AperiSolve |
| OSINT | Google dork, Wayback Machine, Shodan, exif dan reverse image search |
| Misc | CyberChef, socat, Python |

## Wordlist

- rockyou untuk kata sandi, directory-list-2.3-medium dari SecLists untuk directory brute force.
- SecLists adalah koleksi utama: https://github.com/danielmiessler/SecLists
- Jangan mengunduh wordlist besar ke folder ini. Simpan di folder tools lokal dan catat jalurnya di sini bila sudah ada.
