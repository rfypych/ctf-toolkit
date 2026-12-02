# Cheatsheet Hardening Linux

## Pemeriksaan awal

- Versi dan kernel: `uname -a`, `cat /etc/os-release`.
- Pengguna dan hak sudo: `cat /etc/passwd`, `grep -v nologin /etc/passwd`, `cat /etc/sudoers` dan isi `/etc/sudoers.d/`.
- Layanan dan port: `ss -tulpn`, `systemctl list-units --type=service --state=running`.
- Tugas terjadwal: `crontab -l`, `ls /etc/cron*`, `systemctl list-timers`.

## SSH

- Di `/etc/ssh/sshd_config`: `PermitRootLogin no`, `PasswordAuthentication no` bila login kunci sudah terbukti jalan, `PermitEmptyPasswords no`.
- Batasi pengguna dengan `AllowUsers`, ganti port hanya sebagai pelengkap, bukan pengganti konfigurasi di atas.
- Sesudah mengubah konfigurasi: `sshd -t` untuk memeriksa sintaks, lalu `systemctl restart ssh`. Jangan menutup sesi yang sedang terbuka sebelum sesi baru terbukti bisa masuk.

## Firewall

- UFW: `ufw default deny incoming`, `ufw default allow outgoing`, `ufw allow <port>`, `ufw enable`, `ufw status verbose`.
- Pastikan port manajemen yang sedang dipakai tidak ikut terblokir.

## Pembaruan dan paket

- `apt update && apt upgrade`, periksa paket yang tertahan dan layanan yang perlu direstart.
- Hapus layanan yang tidak dipakai, bukan hanya dimatikan: `apt purge <paket>`.

## Izin berkas

- Cari berkas SUID: `find / -perm -4000 -type f 2>/dev/null`.
- Berkas yang bisa ditulis semua orang: `find / -perm -0002 -type f 2>/dev/null`.
- Izin berkas sensitif: `/etc/shadow` 640 atau lebih ketat, kunci privat SSH 600.

## Akun dan kata sandi

- Kebijakan kata sandi di `/etc/login.defs` dan modul PAM `pam_pwquality`.
- Kunci akun yang tidak dikenal: `usermod -L <user>`, periksa juga kunci asing di `~/.ssh/authorized_keys` setiap pengguna.

## Logging

- `journalctl -xe`, log autentikasi di `/var/log/auth.log`, dan pastikan layanan audit atau minimal rsyslog berjalan.
- Kegagalan login beruntun dicari dengan `grep "Failed password" /var/log/auth.log`.
