# Cheatsheet Cryptography

## Langkah pertama

- Identifikasi skemanya dulu dari data yang diberikan: panjang angka, keberadaan n dan e berarti RSA, blok 16 byte berarti AES, teks yang hanya bergeser berarti cipher klasik.
- CyberChef untuk encoding dan cipher sederhana. dCode untuk cipher klasik yang belum dikenal.

## RSA

- Data dasar: n modulus, e eksponen publik, c ciphertext. Serangan dipilih dari sifat parameternya:
- e kecil (3) dan pesan pendek tanpa padding: akar pangkat tiga dari c, memakai `gmpy2.iroot`.
- Pesan yang sama dikirim ke beberapa penerima dengan e sama: serangan Hastad, gabungkan dengan CRT.
- p dan q berdekatan: faktorisasi Fermat.
- n kecil: faktorkan langsung dengan factordb atau `sympy.factorint`.
- d bocor atau e sangat besar: serangan Wiener.
- Dua modulus berbagi satu prima: GCD dari kedua n menghasilkan faktor bersama.
- Oracle yang memberi tahu padding benar atau salah: padding oracle attack pada PKCS#1 v1.5.

## AES

- Mode ECB: blok plaintext yang sama menghasilkan blok ciphertext yang sama, terlihat dari pola berulang. Bisa diserang dengan byte-at-a-time bila ada oracle append.
- Mode CBC dengan IV yang diketahui atau bisa ditebak: padding oracle bila server membedakan error padding.
- Kunci atau IV yang dipakai ulang pada mode CTR dan GCM membuka hubungan antar ciphertext.

## XOR

- XOR dengan kunci satu byte: coba 256 kemungkinan, nilai dengan skor bahasa Inggris.
- Kunci berulang: tebak panjang kunci dari jarak antar pola berulang, lalu serang per kolom sebagai XOR satu byte.
- Dua ciphertext dengan kunci yang sama: XOR keduanya menghilangkan kunci, lalu crib dragging.

## Hash

- Identifikasi jenis hash dari panjangnya: MD5 32 hex, SHA1 40, SHA256 64.
- Crack kata sandi umum: `hashcat -m 0 hash.txt rockyou.txt` untuk MD5, `-m 100` SHA1, `-m 1400` SHA256.
- John: `john --wordlist=rockyou.txt --format=raw-md5 hash.txt`.

## PRNG

- Output `random` Python bisa diprediksi bila cukup banyak output diketahui (Mersenne Twister, 624 nilai). LCG dipulihkan dari beberapa output berurutan dengan aljabar modular.
