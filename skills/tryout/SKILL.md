---
name: tryout
description: Use when asked to generate a realistic practice exam, mock test, UTS/UAS simulation, or quiz from lecture slides/PDFs or past exams, producing a clean exam question PDF and a separate answer-key & grading-rubric PDF. Gunakan untuk membuat simulasi ujian (tryout) beserta lembar kunci jawaban dan rubrik penilaian terpisah.
---

# Tryout (Simulasi Ujian)

Buat paket simulasi ujian (Kuis / UTS / UAS) yang realistis dari materi kuliah atau contoh soal tahun lalu, lengkap dengan **dua dokumen PDF terpisah**: lembar soal bersih untuk dikerjakan mandiri dan lembar pembahasan + rubrik penilaian untuk mengoreksi hasil.

## 1. Pindai Materi & Konfirmasi Spesifikasi Ujian

1. Pindai dokumen materi (dan soal tahun lalu bila dilampirkan) menggunakan pembaca PDF atau `../summarizer-md/scripts/ingest.py`.
2. Jika pengguna belum menentukan format ujian di prompt, tanyakan secara ringkas dalam **1 pesan**:
   - **Komposisi soal:**
     - **Campuran** *(default: 10 Pilihan Ganda @4 poin + 4 Esai/Kasus @15 poin = 100 poin, durasi 90–120 menit)*
     - **Esai / Hitungan / Studi Kasus saja** *(mis. 5 soal berbobot total 100 poin)*
     - **Pilihan Ganda saja** *(mis. 20–25 soal total 100 poin)*
   - **Karakter ujian sesuai mata kuliah** *(rekomendasikan otomatis)*:
     - **Hitungan & Algoritma** *(CS, Matematika, Fisika, Teknik)*: soal penelusuran (*trace*) tabel/pohon/graf, perhitungan bertahap, analisis kompleksitas/pembuktian singkat, dan kasus batas (*edge cases*).
     - **Hafalan, Konsep & Kasus** *(Biologi, Kedokteran, Farmasi, Hukum, Sosial)*: skenario kasus aplikatif/fisiologis, pengurutan mekanisme/siklus, pembeda konsep yang mirip, serta pilihan ganda dengan opsi pengecoh (*distractors*) yang masuk akal.
3. Lewati pertanyaan yang sudah dijawab di prompt, atau gunakan pengaturan default yang seimbang bila pengguna menulis *"langsung saja"*.

## 2. Aturan Kualitas Soal & Larangan Bocoran

- Sebar soal secara proporsional mencakup seluruh bab utama dari materi sumber (jangan menumpuk di bab awal saja).
- **DILARANG mencantumkan nomor halaman atau nomor slide sumber** (`hlm. 17–20`, `slide 12`) baik di lembar soal maupun di lembar pembahasan.
- **Lembar Soal harus 100% bersih dari petunjuk/bocoran jawaban.** Cantumkan bobot poin secara eksplisit di setiap bagian dan nomor soal (misalnya `**[15 Poin]**`) sehingga totalnya pas `100 Poin` (atau total poin yang diminta).
- Setiap soal Pilihan Ganda memiliki 4 atau 5 opsi (`A`–`D` atau `A`–`E`) dengan tepat satu jawaban paling tepat dan pengecoh yang menguji miskonsepsi umum.

## 3. Hasilkan Dua Berkas Markdown & Dua PDF Terpisah

### Berkas 1: `<Nama>-Tryout-Soal.md` → `<Nama>-Tryout-Soal.pdf` (`template: "ujian"`)

Gunakan YAML frontmatter khusus template ujian (tanpa `# Daftar Isi`):

```yaml
---
title: "Simulasi UAS Analisis Algoritma"
course: "Analisis Algoritma"
duration: "100 Menit"
total-points: "100 Poin"
exam-note: "Kerjakan secara mandiri tanpa membuka lembar pembahasan. Tunjukkan seluruh langkah perhitungan pada soal esai."
author: "Paket Simulasi Ujian Mandiri"
year: "2026"
lang: "id"
template: "ujian"
theme: "classic-blue"
---
```

Susun soal dengan bab bagian seperti `# Bagian A. Pilihan Ganda (40 Poin)` dan `# Bagian B. Esai & Pemecahan Masalah (60 Poin)`. Sertakan tabel data atau diagram SVG di folder `<Nama>-Tryout-assets/` bila soal membutuhkan visual graf/pohon/skema.

### Berkas 2: `<Nama>-Tryout-Pembahasan.md` → `<Nama>-Tryout-Pembahasan.pdf` (`template: "catatan"`)

Gunakan `template: "catatan"` lengkap dengan `# Daftar Isi`:
- **Ringkasan Kunci Cepat & Tabel Rubrik Penilaian** di bab pertama (daftar kunci huruf PG + rincian pembagian poin tiap tahap pada soal esai agar pengguna bisa menghitung nilai akhirnya secara objektif).
- **Pembahasan Pilihan Ganda:** sebutkan jawaban benar, alasan utamanya, serta mengapa opsi pengecoh salah.
- **Pembahasan Esai / Hitungan:** gunakan format *Diketahui → Ditanya → Rumus & Langkah (`\begin{aligned}...\end{aligned}`) → Hasil & Rubrik Poin per Langkah*.

## 4. Ekspor & Verifikasi Visual Kedua PDF

Jalankan `export_pdf.py` (dari `../summarizer-md/scripts/export_pdf.py` atau lokasi instalasi `summarizer-md`) untuk **kedua** berkas Markdown:

```sh
python3 /lokasi/summarizer-md/scripts/export_pdf.py "Nama-Tryout-Soal.md"
python3 /lokasi/summarizer-md/scripts/export_pdf.py "Nama-Tryout-Pembahasan.md"
```

Periksa kedua PDF secara visual (pastikan jumlah total poin konsisten 100%, penomoran soal dan kunci cocok 1-ke-1, tabel tidak melebihi 5–6 kolom, dan tidak ada teks SVG terpotong), lalu serahkan tautan keempat berkas (`.md` & `.pdf` Soal serta `.md` & `.pdf` Pembahasan) kepada pengguna.
