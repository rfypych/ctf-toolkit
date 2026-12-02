# Writeup: [Nama Challenge] (Web)

| Aspek | Detail |
| --- | --- |
| Event | |
| Poin | |
| URL | |
| Status | Solved / Unsolved |

## Ringkasan

Satu kalimat: fitur apa yang rentan dan jenis celahnya apa (SQL injection, XSS, SSRF, SSTI, IDOR, file upload, JWT, dan sebagainya).

## Recon

- Teknologi dan versi (header, favicon, komentar HTML, file robots.txt):
- Endpoint yang ditemukan (dari browsing manual, directory brute force, atau source):
- Parameter yang menarik:

## Analisis celah

- Input pengguna masuk ke fungsi apa, dan sanitasi apa yang kurang:
- Bukti awal celah (error message, perbedaan respons true dan false, time delay):

## Eksploitasi

Request mentah yang membuktikan celah:

```http
POST /endpoint HTTP/1.1
Host: target
Content-Type: application/x-www-form-urlencoded

param=payload
```

Tahapan dari bukti awal sampai flag, satu per satu, beserta alasan tiap langkah bekerja.

## Flag

```text
flag{...}
```

## Pelajaran

- Pola pengenalan celah ini di challenge lain:
- Bypass yang dipakai dan mengapa filter awal gagal menghentikannya:
