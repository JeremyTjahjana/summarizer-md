---
name: summarizer-md
description: Use when asked to turn a PDF, scanned handout, or PowerPoint into structured Markdown study notes and a styled PDF, explain formula-heavy or memorization-heavy course material in clear textbook style, or export existing Markdown in study-note style. Gunakan untuk membuat rangkuman sekaligus penjelasan materi kuliah (fleksibel konsep+hitungan, hitungan/algoritme, maupun hafalan/mekanisme) dan ekspor PDF catatan belajar.
---

# Summarizer MD

Buat catatan belajar mandiri yang **merangkum struktur materi sekaligus MENJELASKAN isinya dengan jernih** seolah mengajar pembaca yang belum hadir di kelas. Gunakan bahasa Indonesia yang ramah, mengalir, dan langsung ke inti (kecuali pengguna meminta bahasa lain). Pertahankan istilah teknis yang lazim dan jelaskan saat pertama kali diperkenalkan. Untuk permintaan ekspor ulang berkas Markdown yang sudah ada, langsung jalankan ekspor tanpa tanya awal.

---

## 1. Pindai Sumber & Tanya Cepat Tingkat Kedalaman (Minim Pertanyaan)

Sebelum menulis catatan baru:

1. **Jalankan pemindai sumber terlebih dahulu:**
   ```sh
   python3 /lokasi/summarizer-md/scripts/ingest.py "sumber.pdf"
   ```
   *(Juga mengonversi `.ppt`/`.pptx`/`.doc`/`.docx` otomatis lewat LibreOffice headless.)* Perhatikan output `Total halaman`, `estimasi hal. materi bersih`, `Saran penulisan`, daftar judul per halaman, serta daftar halaman bertanda **`[RENDER]`** (`Wajib cek visual`).

2. **Tanyakan tingkat kedalaman dalam 1 pesan singkat (tanpa interogasi panjang):**
   - **Tema warna PDF selalu default `classic-blue`** — jangan pernah menanyakan warna tema kecuali pengguna memintanya sendiri (`emerald` atau `monochrome`).
   - Jika pengguna belum menentukan tingkat kedalaman di prompt awal, kirim **1 pesan ringkas** yang menanyakan **seberapa detail** catatan yang diinginkan, disertai **rekomendasi otomatis** untuk gaya materi & latihan akhir sehingga pengguna cukup membalas satu kata (mis. *"detailed"*, *"in-depth"*, atau *"oke"*):
     1. **Tingkat Kedalaman (*pilih salah satu*):**
        - **`Ringkas`** — ikhtisar cepat: fokus pada definisi inti, poin konsep pokok, rumus utama, dan tabel ringkasan (minim uraian panjang & contoh).
        - **`Detailed` *(Rekomendasi)*** — merangkum **dan menjelaskan** konsep dengan jernih (*mengapa & bagaimana*), diagram SVG untuk *header*/arsitektur/alur utama, tabel pembeda, serta contoh soal terbahas pada tiap topik/rumus inti secara proporsional.
        - **`In-Depth`** — paling detail setara buku teks/diktat penuh: uraian mendalam + penjelasan pelengkap (*gap-filling*) bila slide singkat, bedah tiap *field*/komponen & kasus batas (*edge cases*), SVG menyeluruh, serta pembahasan langkah demi langkah untuk **seluruh** contoh, studi kasus, soal bergambar, dan latihan di dalam slide.
     2. **Paket Rekomendasi Otomatis** *(sebutkan dalam 1–2 baris; pengguna cukup menyebut jika ingin mengubah)*:
        - **Gaya Materi** *(pilih rekomendasi otomatis dari hasil pindaian)*:
          - **`Fleksibel (Konsep + Hitungan)`** *(opsi tengah/rekomendasi utama untuk sebagian besar mata kuliah — menyesuaikan porsi penjelasan konsep/mekanisme dan penurunan/hitungan secara dinamis di tiap bab)*,
          - **`Hitungan, Rumus & Algoritme`** *(Matematika, Analisis Algoritme, Fisika)*, atau
          - **`Hafalan, Konsep & Mekanisme`** *(Biologi, Kedokteran, Hukum, Sosial)*.
        - **Latihan Tambahan di Akhir:** default **tanpa bab kuis tambahan di akhir** *(pengguna dapat meminta tambahan PG dan/atau Esai bila perlu; catatan: contoh soal terbahas di dalam materi bab tetap wajib ada pada `Detailed` dan `In-Depth`)*.
        - *(Hanya jika melampirkan $>1$ berkas yang perannya ambigu: konfirmasi singkat mana materi utama vs contoh soal.)*

3. **Langsung jalan bila sudah jelas:** jika pengguna menulis *"langsung saja"*, *"pakai default"*, atau sudah menyebut tingkat kedalaman di awal, lewati pertanyaan, sebutkan profil yang dipakai dalam 1 baris (`Detailed` + gaya rekomendasi + `classic-blue`), lalu langsung kerjakan.

---

## 2. Kontrak 3 Tingkat Kedalaman & Skala Multi-Pass Proporsional

Sesuaikan kedalaman penjelasan, jumlah contoh, cakupan SVG, dan jumlah tahap penulisan (*multi-pass*) secara ketat menurut level yang dipilih:

| Dimensi | `Ringkas` (*Overview*) | `Detailed` *(Rekomendasi Default)* | `In-Depth` (*Diktat / Buku Teks Penuh*) |
| :--- | :--- | :--- | :--- |
| **Kedalaman Penjelasan** | Poin terstruktur, definisi tajam, rumus pokok siap pakai, dan tabel perbandingan ringkas. | **Merangkum & menjelaskan**: ubah poin slide menjadi paragraf pengajaran yang menjelaskan *mengapa* konsep ada, *bagaimana* mekanismenya, dan arti tiap variabel/*field*. Deduplikasi slide *review* yang berulang. | **Eksplanasi buku teks + *gap-filling***: uraian naratif menyeluruh, alasan desain, analogi intuitif, kasus batas (*edge cases* / *failure modes*), serta penjelasan pelengkap mendalam saat slide hanya menulis kata kunci. |
| **Granularitas Subbab** | Kelompokkan subtopik serumpun secara padat. | Setiap protokol, struktur *header*, mekanisme utama, atau tipe *problem*/algoritme punya subbab `## X.Y.` sendiri (**dilarang melebur banyak topik besar ke 1 subbab**). | Pemecahan subbab paling rinci untuk setiap mekanisme, struktur *header*/pesan, varian algoritme, kerentanan, dan studi kasus. |
| **Contoh Soal di Dalam Materi** | Contoh singkat hanya pada 1–2 rumus paling sentral. | **1 contoh soal terbahas lengkap** untuk setiap rumus, algoritme, atau studi kasus utama (termasuk soal bergambar kunci di dalam slide). | **Tuntas 100% & kaya contoh**: bahas langkah demi langkah **seluruh** contoh, studi kasus, soal gambar, dan latihan/kuis tanpa kunci di slide + buat contoh numerik tambahan bagi rumus yang belum punya contoh. |
| **Visualisasi SVG** | 1–4 SVG hanya untuk bagan paling esensial. | SVG untuk *bit-grid header* protokol, arsitektur berlapis, topologi, dan *trace* utama (4–6 SVG materi sedang; **8–12 SVG** bundel besar). | SVG komprehensif untuk seluruh format *header*/pesan, tumpukan arsitektur, semua topologi studi kasus, pohon/graf *trace*, dan siklus (**12–18+ SVG** bundel besar). |
| **Strategi Penulisan (*Multi-Pass*)** | **1 tahap** (*single-pass*); padat dan cepat dibaca (~35–50% panjang `Detailed`). | **Multi-pass per 2 bab** (`write_file` $\to$ `Append=true`) bila $> 45$ hal. bersih agar tidak terpotong batas token satu giliran. | **Wajib tulis bertahap per 1 bab** (`write_file` Daftar Isi + Bab 1 $\to$ `Append=true` Bab 2..N) agar tiap bab maksimal tanpa kompromi token. |

> **Kalibrasi Skala Lintas Mata Kuliah (Penting!):**
> Menulis seluruh dokumen besar dalam **1 kali panggilan `write_file`** selalu terbentur plafon token keluaran (~35–45 KB / ~18 halaman PDF), sehingga materi 300 slide ikut terperas menjadi dangkal dan generik. Sebaliknya, menyalin ulang slide sampul/*outline*/*review* membuat catatan bertele-tele.
> - Gunakan `estimasi hal. materi bersih` dari `ingest.py` dan mendeduplikasi slide *review* antar-pertemuan.
> - **Pacing per bab pada materi tunggal vs bundel besar:** Untuk slide **1 pertemuan tunggal** (`20–50` slide), jadikan tiap subtopik besar sebagai bab tersendiri sehingga level **`Detailed`** menghasilkan sekitar **~8–16 halaman PDF** (dan materi menengah `50–90` slide sekitar **~16–26 halaman PDF**). Sebaliknya, untuk **bundel gabungan UTS/UAS** (`> 150` slide lintas banyak pertemuan, umumnya 6–8 modul), jadikan **1 modul/pertemuan = 1 bab utama** dengan ritme rata-rata **~4–6 halaman PDF per bab** pada level **`Detailed`** (fokus pada penjelasan konsep inti, 1–2 SVG struktur/*header* terpenting per bab, dan 1 contoh terbahas per rumus/mekanisme utama $\to$ total proporsional **~30–38 halaman PDF**), sedangkan pada level **`In-Depth`** perluas menjadi **~7–10+ halaman PDF per bab** (**~45–65+ halaman PDF** total) dengan membedah seluruh *field* dan seluruh latihan/studi kasus di slide.

---

## 3. Prinsip "Merangkum DAN Menjelaskan" & Pemeriksaan Slide Visual

### A. Wajib Periksa Halaman `[RENDER]` (Gambar Header, Diagram & Soal Visual)
Banyak slide kuliah menyisipkan **format *header* paket (*bit-grid*)**, **skema arsitektur**, atau **soal hitungan di dalam gambar PNG/JPEG** sehingga angkanya sama sekali tidak muncul di ekstraksi teks biasa (`pdftotext`).
- Sebelum menulis bab terkait (khususnya pada `Detailed` dan `In-Depth`), **render halaman bertanda `[RENDER]` dari `ingest.py`** menggunakan:
  ```sh
  pdftoppm -png -r 140 -f N -l M "sumber.pdf" "/folder-scratch/page"
  ```
  lalu baca gambar halaman tersebut agar tidak ada gambar *header*, topologi studi kasus, atau soal bergambar (seperti soal perhitungan *Checksum* pada gambar *header*) yang terlewat.

### B. Ubah Poin Slide Menjadi Penjelasan yang Mengajar (Khusus `Detailed` & `In-Depth`)
Slide PPT hanyalah kerangka lisan dosen. Jangan menyalin *bullet* slide menjadi *bullet* pendek yang generik! Untuk setiap subbab utama, bangun alur pengajaran yang utuh:
1. **Intuisi & Latar Masalah (*Mengapa ada?*):** Jelaskan dalam paragraf pembuka masalah nyata apa yang muncul tanpa konsep/protokol/rumus tersebut, serta tujuan perancangannya.
2. **Mekanisme, Struktur / Header, atau Algoritme (*Bagaimana cara kerjanya?*):**
   - Jelaskan cara kerja secara berurutan beserta **alasan di balik aturan/batasannya** (misalnya *mengapa reassembly hanya di host tujuan*, *mengapa hanya perlu memeriksa 6 titik di strip*, atau *mengapa utilisasi $\rho \to 1$ membuat antrean meledak*).
   - Bila slide terlalu singkat (hanya menulis kata kunci/singkatan), **tambahkan penjelasan pelengkap yang akurat** agar pembaca benar-benar mengerti tanpa harus mencari buku lain.
   - Jika konsep memiliki **struktur *header* protokol/paket (*32-bit word layout*), format pesan, arsitektur berlapis, topologi, atau siklus proses**, **gambarkan dalam diagram SVG** lalu jelaskan fungsi tiap *field*/bagian secara terstruktur di bawahnya.
3. **Contoh Soal & Pembahasan Bertahap:**
   - Setiap rumus, perhitungan, protokol pelacakan (*trace*), atau algoritme utama **wajib disertai contoh konkret yang diselesaikan dari awal sampai akhir** menggunakan pola:
     - **Diketahui:** data masukan, satuan, atau topologi/parameter awal.
     - **Ditanya:** besaran, tabel *trace*, alokasi, atau hasil akhir yang dicari.
     - **Rumus dan langkah:** rumus umum $\to$ substitusi angka langkah demi langkah dalam blok `$$...$$` (`aligned`) atau tabel *trace* bertahap.
     - **Hasil dan interpretasi:** makna hasil akhir dalam konteks persoalan.
   - Selesaikan studi kasus atau soal latihan yang tertanam di slide sumber (meskipun slide tidak mencantumkan kunci jawabannya). Bila sumber tidak memberi contoh angka untuk suatu rumus penting, **buat contoh angka yang realistis** dan tandai sebagai ilustrasi tambahan.

### C. Adaptasi Gaya Materi (`Fleksibel`, `Hitungan`, `Hafalan`)
- **`Fleksibel (Konsep + Hitungan)` *(Default Adaptif)*:** Jangan memaksakan satu cetakan kaku ke seluruh dokumen. Pada bab/subbab yang bermuatan **hitungan & algoritme**, tampilkan definisi formal, pseudokode/rumus, contoh angka bertahap, tabel *trace*, dan analisis kompleksitas/kasus batas. Pada bab/subbab yang bermuatan **konsep, protokol & mekanisme**, tampilkan penjelasan alur bernomor (*pemicu $\to$ tahapan $\to$ hasil*), diagram SVG *header*/arsitektur/siklus, **Tabel Pembeda (*Differential Comparison Table*)** untuk konsep mirip yang sering tertukar di ujian, serta kotak `> **Hafalan cepat:**` atau `> **Jebakan ujian:**`.
- **`Hitungan, Rumus & Algoritme`:** Pisahkan tiap tipe *problem* klasik/algoritme ke subbab tersendiri; wajib sertakan pseudokode/rumus, contoh angka lengkap, tabel *trace*/pohon rekursi SVG, dan tabel ringkasan kompleksitas/syarat optimalitas.
- **`Hafalan, Konsep & Mekanisme`:** Fokus pada hierarki/taksonomi berjenjang, hubungan sebab-akibat, tahapan mekanisme/jalur fisiologis bernomor + diagram siklus/komponen SVG, serta Tabel Pembeda komprehensif. Jangan memaksakan blok LaTeX bila materi murni deskriptif.

---

## 4. Aturan Format, Rumus, Tabel, dan Standar SVG

- **Hierarki Judul & Daftar Isi:** Pakai satu H1 tanpa nomor sebagai judul utama dokumen, diikuti `# Daftar Isi` berisi tautan anchor GFM (bab dan subbab), lalu `# 1. Bab` dan `## 1.1. Subbab` (gunakan `###` bila subbab panjang membutuhkan pemisah visual antara mekanisme, struktur *header*, dan contoh soal).
- **DILARANG mencantumkan nomor halaman atau nomor slide sumber di isi catatan:** Jangan pernah menulis `(hlm. 17–20)`, `(hal. 84)`, `(slide 24)`, atau frasa seperti *"pada slide kuliah dijelaskan..."* di dalam paragraf, judul, maupun contoh — **kecuali** diminta pengguna secara eksplisit. Tulis catatan sebagai buku belajar mandiri yang utuh.
  - Letakkan kredit sumber satu kali saja pada metadata YAML `author` di *footer* secara ringkas (**maksimal ~65 karakter** agar tidak terlipat menjadi 2 baris dan menabrak nomor halaman `(x/y)`).
  - Bila ada halaman sumber yang rusak/buram hingga tidak terbaca, laporkan singkat di pesan chat kepada pengguna, jangan mengotori isi PDF catatan.
- **Kotak Callout:** Gunakan `> **Inti penting:** ...`, `> **Jebakan ujian:** ...`, `> **Catatan:** ...`, atau `> **Hafalan cepat:** ...` untuk simpulan dan poin krusial.
- **Rumus Terpusat & Sejajar (`aligned`):** Pakai `$...$` hanya untuk simbol atau notasi pendek sebaris (mis. $n$, $O(n \log n)$, $\rho = \lambda/\mu$). Letakkan setiap rumus utama, substitusi angka, pecahan, atau penurunan multi-langkah di baris tersendiri menggunakan `$$...$$` dengan `\begin{aligned}...\end{aligned}` dan `&=` agar tanda `=` sejajar rapi ke bawah, diapit kalimat pengantar dan simpulan singkat:
  ```markdown
  Substitusikan nilai peluang bersyarat pada kedua kondisi sprinkler:

  $$
  \begin{aligned}
  P(W \mid R) &= P(W \mid R, S)\,P(S) + P(W \mid R, \neg S)\,P(\neg S) \\
              &= (0{,}95)(0{,}20) + (0{,}90)(0{,}80) \\
              &= 0{,}19 + 0{,}72 = \mathbf{0{,}91}.
  \end{aligned}
  $$

  Artinya, peluang rumput basah saat hujan adalah **91%**.
  ```
- **Batas Lebar Tabel A4 (Maksimal 5–6 Kolom):** Jangan membuat tabel melebar $>6$ kolom pada halaman A4 potret karena teks akan berdesakan. Untuk perbandingan dengan banyak atribut, *transpose* menjadi tabel vertikal atau pecah menjadi dua tabel yang proporsional.
- **Standar Diagram SVG Anti-Terpotong:**
  - Simpan seluruh SVG di folder `<nama-ringkasan>-assets/` sejajar dengan berkas `.md` dan tautkan secara relatif (`![Deskripsi](nama-assets/01-header-ipv4.svg)`).
  - Gunakan `viewBox="0 0 800 H"` (sesuaikan tinggi `H` dengan isi), beri **zona aman margin minimal `24px`** di keempat sisi agar label tidak pernah terpotong, ukuran huruf minimum `10.5px`, `font-family="DejaVu Sans, Arial, sans-serif"`, latar putih eksplisit (`<rect width="800" height="H" fill="#ffffff"/>`), serta kontras warna yang tetap tajam saat dicetak hitam-putih.
  - Untuk **diagram *header* paket/protokol (32-bit bit-grid)**, cantumkan skala penanda posisi bit di bagian atas (`0`, `4`, `8`, `16`, `19`, `24`, `31`) dan lebar bit tiap *field* di dalam kotaknya agar presisi dan mudah dipelajari.
- **Opsi Bab Latihan Mandiri (Hanya Jika Diminta Pengguna):** Letakkan bab **Latihan** di bagian paling akhir (default bila diminta: 3 soal esai dan/atau 5 pilihan ganda 4 opsi) diikuti **Kunci Jawaban & Pembahasan** lengkap.

---

## 5. Ekspor PDF dan Verifikasi Visual Wajib

Sertakan metadata YAML di awal berkas Markdown (tema default selalu `classic-blue`):

```yaml
---
title: "Ringkasan Materi Kuliah"
author: "Sumber: Materi Kuliah Ilmu Komputer"
year: "2026"
running-title: "Ringkasan Materi Kuliah"
lang: "id"
template: "catatan"       # catatan (default) | cheatsheet | ujian
theme: "classic-blue"     # classic-blue (default) | emerald | monochrome
---
```

Jalankan ekspor PDF dengan path aktual ke `export_pdf.py`:

```sh
python3 /lokasi/summarizer-md/scripts/export_pdf.py "catatan.md"
```

Gunakan `-o "hasil.pdf"` bila pengguna meminta lokasi keluaran berbeda, dan pastikan `python3`, `pandoc`, serta `typst` tersedia sebelum ekspor.

**Verifikasi visual sebelum menyerahkan hasil:**
1. Cek jumlah halaman dengan `pdfinfo "catatan.pdf"` untuk memastikan skalanya proporsional dengan tingkat kedalaman (`Ringkas` / `Detailed` / `In-Depth`) dan tidak terpotong di tengah.
2. Render beberapa halaman kunci yang memuat Daftar Isi, diagram SVG (*header*/graf/siklus), tabel lebar, dan blok rumus memakai `pdftoppm -png -r 140`, lalu periksa secara visual bahwa tidak ada teks SVG yang keluar kotak/bertumpuk, tabel rapi, simbol tampil utuh, dan *footer* tetap satu baris. Perbaiki dan ekspor ulang bila ditemukan cacat tata letak, kemudian berikan tautan berkas `.md` dan `.pdf` kepada pengguna.
