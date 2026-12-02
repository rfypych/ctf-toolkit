# Cheatsheet Forensik Digital

## Langkah pertama untuk semua artefak

- Jangan bekerja pada berkas asli. Buat salinan, hitung hash salinan dengan `sha256sum`, dan analisis salinannya.
- Identifikasi jenis berkas dari isinya, bukan dari ekstensinya: `file <berkas>`.
- `strings <berkas> | grep -i flag` dan `xxd <berkas> | head` untuk gambaran cepat.

## Metadata dan steganografi

- `exiftool <berkas>` untuk metadata foto dan dokumen, termasuk kolom komentar dan GPS.
- `binwalk <berkas>` untuk mencari berkas yang tertanam, `binwalk -e` untuk mengekstraknya.
- Foto: `steghide info <file.jpg>`, `zsteg <file.png>` untuk PNG dan BMP, dan periksa kanal warna di StegOnline atau aperisolve.
- Audio: buka di Audacity atau Sonic Visualiser, periksa spectrogram.
- Arsip: `7z l <arsip>` melihat isi tanpa mengekstrak, perhatikan arsip bersarang dan kata sandi dari petunjuk challenge.

## Memory forensics (Volatility 3)

- Identifikasi: `vol -f dump.mem windows.info`.
- Proses: `windows.pslist`, `windows.pstree`, proses induk yang tidak wajar adalah petunjuk awal.
- Jaringan: `windows.netscan`. Baris perintah: `windows.cmdline`.
- Ekstrak berkas dari proses: `windows.dumpfiles --pid <pid>`.
- Kredensial: `windows.hashdump` dan `windows.lsadump` bila soal mengarah ke sana.

## Analisis PCAP (Wireshark dan tshark)

- Filter dasar: `http`, `dns`, `tcp.port == 80`, `frame contains "flag"`.
- Ikuti aliran: Follow TCP Stream dan Follow HTTP Stream pada paket yang mencurigakan.
- Ekspor objek: File, Export Objects, HTTP untuk mengambil berkas yang lewat.
- Dari terminal: `tshark -r file.pcap -Y "http" -T fields -e http.request.uri`.
- Periksa DNS tunneling (query panjang dan tidak wajar) serta protokol ICMP bila data keluar dalam potongan kecil.

## Log dan timeline

- Urutkan berdasarkan waktu sebelum menyimpulkan apa pun. Serangan dibaca sebagai rantai: login, eskalasi, aksi.
- `grep` untuk IP atau pengguna tertentu, lalu perluas konteksnya dengan `-B5 -A5`.
