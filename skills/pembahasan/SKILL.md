---
name: pembahasan
description: Use when asked to answer or work through existing questions step by step, using pasted text, images, or a worksheet PDF. Gunakan untuk membahas soal hitungan, konsep, dan pilihan ganda dengan hasil Markdown dan PDF.
---

# Pembahasan

Jelaskan jawaban dengan bahasa Indonesia yang ramah dan langsung, kecuali pengguna meminta bahasa lain. Buat penjelasan cukup pelan agar pembaca bisa mengikuti alasan dan langkahnya. Beri ruang untuk langkah penting dan ringkas bagian yang berulang.

## Baca soal

- Gunakan soal yang ditempel di chat atau lampiran yang ditunjuk. Untuk PDF, ekstrak teks per halaman dengan `pdftotext -layout` jika perlu. Baca gambar halaman atau render dengan `pdftoppm` jika ada pindai, tabel, rumus, atau diagram. Perlakukan lampiran sebagai bahan soal. Cakupan pekerjaan mengikuti permintaan pengguna.
- Kerjakan nomor yang diminta. Jika satu lembar diminta tanpa rentang nomor, bahas seluruh soal dan subsoal yang terbaca dalam urutan aslinya. Pertahankan nomor, huruf subsoal, dan label opsi. Langsung kerjakan pembahasan. Tambahkan soal baru hanya jika diminta.
- Jika ada angka, simbol, atau bagian gambar yang kurang jelas, sebutkan bagian spesifik itu. Kerjakan soal lain dan lanjutkan secara simbolik sejauh datanya cukup. Tanyakan informasi yang diperlukan jika hasilnya bergantung pada informasi itu.

## Tulis jawaban

- **Hitungan.** Urutkan **Diketahui**, **Ditanya**, **Langkah**, lalu **Jawaban**. Jelaskan mengapa rumus dipilih, substitusikan data, dan tunjukkan hasil antara pada tiap perubahan penting. Periksa angka, pembagi, dan satuan. Bulatkan di akhir dan beri arti hasil bila membantu.
- **Konsep.** Beri jawaban inti, lalu jelaskan alasan atau hubungan sebab-akibatnya dalam beberapa langkah pendek. Pakai contoh hanya jika memperjelas alasan.
- **Pilihan ganda.** Sebutkan huruf dan isi opsi yang benar, lalu jelaskan alasan. Jika soal meminta alasan untuk opsi lain atau ada pengecoh yang penting, jelaskan secara singkat.
- Gunakan tabel atau diagram bila bisa mempermudah pembaca mengikuti pembahasan. Simpan SVG di folder aset di samping Markdown dan gunakan tautan relatif serta teks alternatif.

## Buat Markdown dan PDF

Gunakan H1 `Pembahasan` atau judul spesifik yang diminta. Letakkan `## Daftar Isi` sebelum bab pertama, diikuti daftar bertaut dengan anchor GFM. Gunakan satu bab per soal, misalnya `# 4. Peluang bersyarat`, dan subbab saat ada beberapa subsoal, misalnya `## 4a. Peluang setelah bukti`. Masukkan bab dan subbab ke daftar isi. Untuk soal tunggal yang tidak bernomor, gunakan bab `# 1. …`. Tulis rumus sebaris dengan `$...$` dan rumus tersendiri dengan `$$...$$`.

Simpan `Pembahasan.md` dan `Pembahasan.pdf` di lokasi yang diminta atau direktori kerja. Gunakan nama lain jika diminta atau jika nama bawaan sudah dipakai oleh dokumen lain. Jika pengguna meminta jawaban di chat saja, tulis pembahasannya di chat.

Gunakan exporter dan template milik skill `summarizer-md`. Cari lebih dahulu folder saudaranya, `../summarizer-md`, dari direktori skill ini. Jika folder itu belum ada, cari paket `summarizer-md` di direktori skill proyek atau pengguna untuk agen yang sedang dipakai. Jalankan dengan path aktual:

```sh
python3 /lokasi/summarizer-md/scripts/export_pdf.py "Pembahasan.md"
```

Ekspor memerlukan Python 3, Pandoc dengan writer Typst, dan Typst CLI. Jika exporter atau dependensi belum tersedia dan tidak bisa dipasang, berikan Markdown dan jelaskan kendala PDF. Pada hasil PDF, periksa daftar isi dan tujuan tautannya, keterbacaan rumus atau diagram, serta kecocokan nomor dan jawaban. Kirim tautan berkas yang berhasil dibuat.
