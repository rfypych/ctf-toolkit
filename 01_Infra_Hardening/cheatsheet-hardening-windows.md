# Cheatsheet Hardening Windows

## Pemeriksaan awal

- Versi: `winver`, `systeminfo`.
- Pengguna dan grup admin: `net user`, `net localgroup administrators`.
- Layanan berjalan: `Get-Service | Where-Object Status -eq Running` di PowerShell.
- Program mulai otomatis: folder Startup, `HKCU` dan `HKLM\...\Run`, serta Task Scheduler.

## Akun dan kebijakan

- Nonaktifkan akun Guest dan akun bawaan yang tidak dipakai.
- Kebijakan kata sandi dan lockout: `secpol.msc` atau `net accounts`.
- Aktifkan audit logon lewat Local Security Policy supaya percobaan masuk tercatat di Event Viewer.

## Firewall dan jaringan

- Windows Defender Firewall: ketiga profil (Domain, Private, Public) dalam keadaan On.
- Periksa aturan inbound yang mengizinkan port tidak perlu: `wf.msc`, urutkan menurut port.
- Nonaktifkan SMBv1: `Disable-WindowsOptionalFeature -Online -FeatureName SMB1Protocol`.

## Pembaruan dan perlindungan

- Windows Update berjalan dan tidak tertunda.
- Microsoft Defender: perlindungan real-time aktif, definisi terbaru, dan tidak ada exclusion folder yang mencurigakan.
- BitLocker aktif pada drive sistem bila edisi Windows mendukungnya.

## Layanan yang lazim dimatikan pada soal hardening

- Remote Registry, Telnet bila ada, dan layanan berbagi lama yang tidak diminta soal.
- Setiap layanan yang dimatikan dicatat alasannya, karena soal LKS menilai fungsi yang diminta tetap berjalan.
