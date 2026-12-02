# Cheatsheet SOC dan Blue Team

## Membaca log autentikasi Linux

- Login gagal: `grep "Failed password" /var/log/auth.log`.
- Login berhasil: `grep "Accepted" /var/log/auth.log`.
- Ringkasan per IP: `grep "Failed password" /var/log/auth.log | awk '{print $(NF-3)}' | sort | uniq -c | sort -nr`.
- Pola brute force: banyak kegagalan dari satu IP dalam waktu singkat, sering diikuti satu keberhasilan. Keberhasilan sesudah rentetan kegagalan adalah temuan terpenting, bukan kegagalannya.

## Triage insiden

1. Apa yang terjadi, dibuktikan baris log atau alert apa.
2. Kapan mulai dan kapan berakhir, dalam satu zona waktu yang konsisten.
3. Akun, IP, dan host apa saja yang terlibat.
4. Apakah serangan berhasil, dan bukti keberhasilannya apa.
5. Rekomendasi: blokir IP, paksa ganti kata sandi, periksa aksi sesudah login.

## Wazuh

- Dashboard menampilkan alert yang terindeks dari agent. Saring menurut rule level dan agent name sebelum membaca satu per satu.
- Rule group yang paling sering relevan: authentication_failed, authentication_success, sshd, web, dan syscheck untuk perubahan berkas.
- Alert bernilai rendah yang berulang dari sumber yang sama bisa menandakan scanning, bukan kompromi. Bedakan keduanya dari ada tidaknya keberhasilan sesudahnya.

## Sigma dan YARA, konsep dasar

- Sigma adalah aturan deteksi atas log, ditulis dalam YAML, dan bisa dikonversi ke bahasa query SIEM.
- YARA adalah aturan pencocokan pola atas berkas, memakai string dan kondisi.
- Aturan yang baik menyebut sumber log, pola yang dicari, dan kondisi yang memisahkan serangan dari aktivitas normal.

## Menulis laporan insiden singkat

Struktur: ringkasan satu paragraf, kronologi bernomor, bukti (potongan log yang relevan saja), dampak, dan rekomendasi. Tanpa bukti, kesimpulan ditulis sebagai dugaan.
