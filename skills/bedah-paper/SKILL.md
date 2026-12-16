---
name: bedah-paper
description: Use when asked to critically dissect, review, or compare academic papers, journal articles, conference proceedings, or thesis chapters into structured Markdown and a styled PDF (including research gap, methodology, results table, limitations, future work, and BibTeX). Gunakan untuk review kritis jurnal/paper ilmiah atau matriks tinjauan pustaka skripsi.
---

# Bedah Paper (Review Kritis Jurnal Ilmiah)

Ubah satu atau beberapa paper ilmiah (jurnal, prosiding konferensi, *preprint*, atau naskah skripsi) menjadi dokumen **bedah literatur kritis** dalam format Markdown dan PDF siap baca/presentasi. Gunakan bahasa Indonesia akademik yang jernih dan lugas (pertahankan istilah teknis asli dalam huruf miring saat diperlukan), kecuali pengguna meminta bahasa lain.

## 1. Pindai Paper & Konfirmasi Mode Review

1. Baca PDF paper menggunakan pembaca PDF bawaan atau `../summarizer-md/scripts/ingest.py` (render halaman berisi grafik eksperimen, tabel hasil utama, dan diagram arsitektur/protokol menggunakan `pdftoppm -png -r 150` agar angka tidak salah kutip).
2. Sesuaikan dengan jumlah dokumen dan tujuan pengguna (tanyakan singkat hanya bila ambigu, misalnya saat pengguna melampirkan >1 paper):
   - **1 Paper (Deep-Dive Review):** bedah mendalam menyeluruh dari *research gap* hingga kelemahan metodologis dan ide riset lanjutan.
   - **Multi-Paper (Comparative Literature Matrix):** buat **Matriks Perbandingan Literatur** lintas paper terlebih dahulu, diikuti ringkasan terstruktur tiap paper dan sintesis celah riset (*research gap*) gabungan untuk skripsi/tesis.

## 2. Struktur Baku Bedah Paper

Gunakan satu H1 judul utama (mis. `# Bedah Paper: <Judul Ringkas Paper>`), `# Daftar Isi` dengan anchor GFM, lalu susun bab-bab berikut (sesuaikan istilah dengan bidang ilmu paper—baik **CS/AI/Teknik** maupun **Biologi/Kedokteran/Sains Eksperimental**):

1. **`# 1. Identitas & Ringkasan Eksekutif (TL;DR)`**
   - Tabel identitas ringkas: *Judul Asli, Penulis & Tahun, Venue/Jurnal, Bidang/Topik, Kode/Dataset (jika tersedia)*.
   - Intisari 3–5 poin: masalah apa yang diselesaikan, pendekatan utamanya, dan temuan kuantitatif terpenting.
2. **`# 2. Latar Belakang & Research Gap`**
   - Apa keterbatasan metode/studi sebelumnya yang mendorong penelitian ini?
   - Rumusan masalah (*problem statement*), hipotesis, dan daftar **Kontribusi Utama** yang diklaim penulis.
3. **`# 3. Metodologi / Arsitektur / Desain Studi`**
   - *Untuk CS / AI / Teknik:* formulasi matematis (`$$...$$` dengan `aligned`), alur pipeline/arsitektur model, fungsi objektif/*loss*, dan kompleksitas/pengaturan hiperparameter kunci.
   - *Untuk Biologi / Kedokteran / Eksperimental:* subjek/sampel, variabel bebas–terikat–kontrol, alur tahapan protokol eksperimen/uji laboratorium, dan metode analisis statistik.
   - **Buat 1 diagram SVG orisinal** (`<nama>-assets/01-metodologi.svg`, `viewBox="0 0 800 H"`, margin aman `24px`) yang memetakan alur metodologi/pipeline paper secara bersih.
4. **`# 4. Eksperimen, Data & Temuan Utama`**
   - Rincian dataset/populasi dan metrik evaluasi yang dipakai.
   - **Tabel Hasil Kuantitatif Utama** (maksimal **5–6 kolom**; kutip angka metrik aktual, perbandingan terhadap *baseline*/*control*, atau nilai $p$-value/signifikansi secara akurat dari tabel paper—jangan hanya menulis *"hasilnya lebih baik"*).
   - Temuan *ablation study* atau analisis sensitivitas yang paling penting.
5. **`# 5. Evaluasi Kritis: Kelebihan, Asumsi & Limitasi`**
   - Bedakan antara **klaim penulis** dan **catatan kritis objektif**: asumsi tersembunyi, potensi ancaman validitas (*bias sampel, ukuran data, biaya komputasi, generalisasi*), serta kasus ketika metode ini gagal atau kurang cocok.
6. **`# 6. Relevansi, Ide Riset Lanjutan & Sitasi`**
   - Peluang ekstensi konkret (misalnya untuk topik skripsi/riset lanjutan atau penerapan praktis).
   - Blok sitasi siap salin dalam format **APA / IEEE** dan blok kode **`BibTeX`** yang akurat.

> **Aturan rujukan:** Jangan menyisipkan `(hlm. 4)` atau `(hal. 7)` berulang-ulang di setiap paragraf kecuali diminta pengguna. Cukup rujuk nomor Tabel/Gambar asli paper bila mengutip hasil spesifik (mis. *"Berdasarkan hasil eksperimen pada dataset X..."*).

## 3. Ekspor PDF & Verifikasi Visual

Gunakan YAML frontmatter `template: "catatan"` dengan `author` singkat (mis. `"Review Paper: Vaswani et al. (2017)"`, maks. ~65 karakter). Jalankan `export_pdf.py` dari `../summarizer-md/scripts/export_pdf.py` (atau lokasi instalasi `summarizer-md`):

```sh
python3 /lokasi/summarizer-md/scripts/export_pdf.py "Nama-bedah-paper.md"
```

Periksa PDF secara visual (pastikan Daftar Isi selaras, angka tabel hasil tidak bertumpuk, diagram SVG metodologi tidak terpotong, dan blok `BibTeX` terbaca rapi), lalu kirimkan tautan berkas `.md` dan `.pdf` kepada pengguna.
