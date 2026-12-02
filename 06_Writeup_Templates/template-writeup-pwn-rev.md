# Writeup: [Nama Challenge] (Pwn / Reverse)

| Aspek | Detail |
| --- | --- |
| Event | |
| Poin | |
| Berkas | |
| Arsitektur | x86 / x64 / ARM |
| Proteksi | PIE, NX, Canary, RELRO (dari checksec) |
| Status | Solved / Unsolved |

## Ringkasan

Satu kalimat: jenis bug atau logika program yang menjadi jalan masuk (buffer overflow, format string, use after free, logika lisensi, dan sebagainya).

## Analisis statis

- Fungsi penting dari dekompilasi dan perannya:
- Titik bug: fungsi atau offset, input apa yang mencapainya, dan batas apa yang tidak diperiksa:

## Analisis dinamis

- Perilaku program saat dijalankan normal:
- Crash pertama: input pemicu, register atau offset yang terkendali:

## Eksploitasi

1. Menentukan offset atau nilai kunci, beserta cara mengukurnya.
2. Membangun payload tahap demi tahap.
3. Hasil akhir di lokal, lalu di remote.

Script lengkap ada di folder `solves`. Potongan inti:

```python
from pwn import *

```

## Flag

```text
flag{...}
```

## Pelajaran

- Cara mengenali bug kelas ini dari dekompilasi:
- Hal yang membuat eksploitasi gagal di percobaan awal:
