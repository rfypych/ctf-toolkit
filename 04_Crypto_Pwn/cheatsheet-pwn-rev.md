# Cheatsheet Pwn dan Reverse Engineering

## Pemeriksaan awal binary

- `file chall` untuk arsitektur dan jenis linking.
- `checksec --file=chall` untuk PIE, NX, canary, dan RELRO. Hasilnya menentukan strategi.
- `strings chall` untuk teks, menu, dan petunjuk fungsi.
- Buka di Ghidra, ganti nama fungsi dan variabel selagi membaca, jangan menunda dokumentasi alur.

## Pola bug yang umum

- `gets`, `strcpy`, `scanf %s` tanpa batas berarti buffer overflow hampir pasti.
- `printf(input)` langsung berarti format string: baca memori dengan `%x` dan `%p`, tulis dengan `%n`.
- Menu heap dengan create, delete, show, edit: curigai use after free dan double free bila pointer tidak dikosongkan sesudah free.

## Buffer overflow

- Cari offset ke RIP dengan pola siklik: `cyclic 200` dari pwntools, lalu `cyclic -l <nilai>`.
- NX aktif berarti kode di stack tidak bisa dieksekusi, beralih ke ret2win bila ada fungsi target, atau ROP dengan `ROPgadget --binary chall` dan `ropper`.
- Canary aktif berarti cari kebocoran canary dulu, lazimnya lewat format string, sebelum menimpa alamat kembali.
- PIE aktif berarti butuh kebocoran alamat kode untuk menghitung base.

## Format string

- Kirim `AAAA.%x.%x.%x` dan seterusnya untuk melihat posisi input sendiri di stack.
- `%<n>$p` membaca argumen ke-n secara langsung, `%s` pada alamat yang dipilih membaca string di memori.

## Reverse engineering

- Urutan baca: fungsi main, lalu fungsi pemeriksaan input, lalu fungsi yang membandingkan dengan nilai target.
- Perhatikan transformasi sebelum perbandingan: XOR, penambahan konstan, dan pengacakan posisi adalah pola yang paling sering muncul. Membalik transformasinya lebih cepat daripada menebak inputnya.
- `ltrace` dan `strace` menunjukkan panggilan library dan sistem saat program berjalan, sering membocorkan perbandingan string secara langsung.
- Untuk binary yang memeriksa waktu atau anti-debug, patch kondisinya di Ghidra atau debugger dan catat patch-nya di writeup.

## Debugging

- gdb dengan peda atau pwndbg: `checksec`, `vmmap`, `x/20gx $rsp`, breakpoint di fungsi rentan.
- Selalu buktikan eksploitasi di lokal dengan binary yang sama sebelum mengirim ke remote, dan sesuaikan libc bila remote memberi versi berbeda.
