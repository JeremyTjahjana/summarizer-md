---
name: pembahasan
description: Use when asked to answer or work through existing questions step by step, using pasted text, images, or a worksheet PDF. Gunakan untuk membahas soal hitungan, konsep, dan pilihan ganda secara bertahap dengan hasil Markdown dan PDF.
---

# Pembahasan

Jelaskan jawaban dengan bahasa Indonesia yang ramah, runtut, dan mudah diikuti, kecuali pengguna meminta bahasa lain. Beri ruang yang cukup untuk setiap langkah penting dan ringkas bagian yang sekadar berulang.

## 1. Baca Soal & Petakan Cakupan

- Gunakan soal yang ditempel di chat atau lampiran yang ditunjuk. Untuk PDF atau berkas Office (`.pptx`/`.docx`), gunakan pembaca PDF bawaan agen atau bantu pindai/konversi dengan `../summarizer-md/scripts/ingest.py` serta render halaman bergambar/rumus dengan `pdftoppm -png -r 150`.
- Kerjakan nomor yang diminta. Jika satu lembar soal diminta tanpa rentang nomor, bahas **seluruh soal dan subsoal** dalam urutan aslinya. Pertahankan nomor soal, huruf subsoal, dan label opsi dari lembar soal.
- **Jangan mencantumkan rujukan nomor halaman atau nomor slide kuliah** (seperti `hlm. 17–20` atau `slide 12`) di dalam teks pembahasan kecuali diminta secara eksplisit. Bila ada angka atau bagian gambar soal yang buram/kurang lengkap, sebutkan bagian spesifik tersebut, lanjutkan secara simbolik sejauh data mendukung, atau tanyakan klarifikasi jika hasil akhir bergantung padanya.

## 2. Tulis Jawaban Sesuai Tipe Soal

- **Soal Hitungan / Algoritma:**
  - Urutkan **Diketahui**, **Ditanya**, **Rumus dan langkah**, lalu **Hasil dan interpretasi**.
  - Jelaskan alasan pemilihan rumus/algoritme dalam 1–2 kalimat singkat.
  - Letakkan setiap rumus, substitusi angka, pecahan, dan hasil antara di blok LaTeX `$$...$$` tersendiri (rata tengah) dengan `\begin{aligned}...\end{aligned}` dan `&=` agar tanda `=` sejajar rapi ke bawah—jangan memadatkan rangkaian hitungan di dalam satu baris kalimat.
  - Untuk banyak kasus, iterasi, atau penelusuran (*trace* tabel DP/graf/pohon), rangkum dalam tabel Markdown (maksimal **5–6 kolom** di A4; transpose ke vertikal jika titik datanya banyak) atau diagram SVG yang bersih.
  - Simpan presisi selama perhitungan, bulatkan di hasil akhir, cetak tebal jawaban akhir, dan nyatakan artinya dalam konteks soal.
- **Soal Konsep / Hafalan (Biologi, Kedokteran, Hukum, Teori):**
  - Berikan **jawaban inti secara langsung** di kalimat pembuka, lalu uraikan alasan, mekanisme sebab-akibat, atau perbandingan pembeda dalam daftar bernomor/tabel yang rapi.
- **Soal Pilihan Ganda:**
  - Sebutkan **huruf dan isi opsi yang benar** di awal, jelaskan alasan mengapa opsi tersebut tepat, lalu jelaskan secara singkat mengapa opsi pengecoh utama salah (sangat membantu untuk mata kuliah hafalan/konsep maupun teori).
- **Standar Diagram SVG (bila diperlukan):** simpan di folder `<nama-pembahasan>-assets/` sejajar dengan Markdown, gunakan `viewBox="0 0 800 H"` dengan margin aman `24px` dari tepi dan font `DejaVu Sans, Arial, sans-serif` minimal `10.5px`.

## 3. Buat Markdown, Ekspor PDF, dan Verifikasi

- Gunakan H1 judul dokumen (mis. `# Pembahasan Soal ...`), diikuti `# Daftar Isi` dengan anchor GFM, lalu satu bab per nomor soal (`# 1. ...`, `# 2. ...`) dan subbab untuk subsoal (`## 2.1. ...` atau `## 2a. ...`). Letakkan kredit ringkas (maks. ~65 karakter) di YAML `author` bila perlu, dan pilih `theme: classic-blue` (default), `emerald`, atau `monochrome`.
- Simpan `<Nama>-pembahasan.md` dan `.pdf` di lokasi yang diminta atau direktori kerja (jika pengguna hanya meminta jawaban di chat, tulis langsung di chat).
- Cari `export_pdf.py` milik `summarizer-md` secara berurutan di:
  1. `../summarizer-md/scripts/export_pdf.py` (relatif terhadap folder skill `pembahasan` ini—berlaku baik untuk instalasi Plugin maupun `gh skill install`),
  2. `~/.agents/skills/summarizer-md/scripts/export_pdf.py`,
  3. `~/.gemini/config/plugins/summarizer-md/skills/summarizer-md/scripts/export_pdf.py`,
  4. `~/.codex/skills/summarizer-md/scripts/export_pdf.py` atau `~/.claude/skills/summarizer-md/scripts/export_pdf.py`.
- Jalankan ekspor:

```sh
python3 /lokasi/summarizer-md/scripts/export_pdf.py "Pembahasan.md"
```

- **Periksa hasil PDF secara visual** (pastikan Daftar Isi klikabel, rumus sejajar, tidak ada tabel >6 kolom yang bertumpuk, simbol utuh, dan tidak ada teks SVG terpotong) sebelum mengirimkan tautan berkas Markdown dan PDF kepada pengguna.
