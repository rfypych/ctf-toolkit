# Cybersecurity Vault

Vault pribadi untuk belajar keamanan siber dan bertanding CTF. Struktur folder mengikuti kisi-kisi LKS Cyber Security, ditambah folder event dan resources.

## Peta folder

| Folder | Isi |
| --- | --- |
| `01_Infra_Hardening` | Cheatsheet hardening Linux dan Windows |
| `02_Web_Exploit` | Cheatsheet eksploitasi web |
| `03_Forensics_SOC` | Cheatsheet forensik digital dan analisis SOC |
| `04_Crypto_Pwn` | Cheatsheet cryptography, pwn, dan reverse engineering |
| `05_CheatSheets` | Referensi umum: CLI Linux, encoding, daftar tools |
| `06_Writeup_Templates` | Template writeup per kategori dan template script solve |
| `07_CTF_Events` | Satu folder per event, dibuat dari `_template-event` |
| `08_Resources` | Kumpulan tautan belajar dan latihan |

## Alur kerja saat lomba

1. Salin `07_CTF_Events/_template-event`, ganti namanya menjadi nama event dan tanggalnya.
2. Catat semua challenge di `tracker.md` pada folder event: kategori, poin, status, dan catatan singkat.
3. Simpan berkas challenge di `files`, script solve di `solves`, dan writeup di `writeups`.
4. Writeup selalu dibuat dari template di `06_Writeup_Templates` selagi ingatan masih segar, bukan sesudah lomba selesai.
5. Temuan pola baru selama lomba ditambahkan ke cheatsheet kategori yang bersangkutan, supaya vault ini tumbuh dari pengalaman nyata.

## Aturan main pribadi

- Flag tidak pernah ditulis di file tracker atau README, hanya di writeup final.
- Setiap solve yang berhasil wajib menyisakan script yang bisa dijalankan ulang, bukan hanya tangkapan layar.
- Writeup ditulis dengan bahasa sendiri: alur, logika, dan pola. Bukan salinan writeup orang lain.
