---
name: cheatsheet
description: Use when asked to create a clean, scannable 4-column exam cheatsheet or open-sheet reference focusing on core high-yield concepts, key formulas, and worked examples from course PDFs, PPTs, or existing notes. Gunakan untuk membuat lembar referensi ringkas 4 kolom yang lapang, fokus pada inti tiap bab, netral ramah mata, dan disertai contoh konkret.
---

# Cheatsheet

Buat lembar referensi **4 kolom** yang **bersih, lega, mudah dipindai, dan berfokus pada konten utama tiap bab** beserta contoh hitungan kunci (default **2 halaman A4 landscape, 4 kolom**, tema netral **`monochrome`** bebas dominasi warna biru). Gunakan bahasa Indonesia yang ringkas dan jernih, kecuali pengguna meminta bahasa lain.

---

## 1. Pindai Sumber & Konfirmasi Singkat

1. Pindai sumber dengan `../summarizer-md/scripts/ingest.py` (mendukung PDF, PPT/PPTX, DOC/DOCX) dan render halaman bertanda `[RENDER]` yang memuat gambar *header*/diagram/soal visual memakai `pdftoppm` bila perlu.
2. **Default otomatis tanpa banyak pertanyaan:**
   - **Tata letak default:** **4 kolom**, **`landscape: true`**, **2 halaman A4** (1 lembar bolak-balik), tema **`monochrome`** (tinta gelap di kertas putih dengan aksen abu-abu tipis — jangan gunakan warna biru pekat kecuali diminta pengguna).
   - Jika pengguna sudah menyebut target halaman (mis. *"1 halaman"* atau *"2 halaman"*) atau menulis *"langsung saja"*, **langsung eksekusi tanpa bertanya**.
   - Jika belum disebut, tanyakan **cukup 1 hal singkat**: apakah targetnya **2 halaman A4 landscape 4 kolom *(default)*** atau ingin jumlah halaman berbeda.

---

## 2. Seleksi Inti Materi & Keterbacaan Visual (Anti-Dempet)

- **Gunakan YAML frontmatter `template: "cheatsheet"`** (tanpa `# Daftar Isi`):

```yaml
---
title: "Cheatsheet UAS Komunikasi Data dan Jaringan Komputer"
author: "Ringkasan Referensi KDJK"
year: "2026"
lang: "id"
template: "cheatsheet"
columns: 4            # default wajib 4 kolom (huruf lega 7.0pt)
landscape: true       # default true agar 4 kolom lapang dan mudah dibaca
theme: "monochrome"   # default netral bersih (hindari blok warna biru berlebihan)
---
```

- **Prinsip Seleksi Inti Bab (*High-Yield Core Only — Anti-Everything-Dump*):**
  - Fokus **hanya pada konten utama dari tiap bab**: konsep pokok, rumus kunci beserta satuan/syarat, tabel pembeda utama, dan contoh perhitungan terpenting.
  - **Wajib Kepanjangan Singkatan:** Setiap singkatan/akronim teknis (seperti `MTU (Maximum Transmission Unit)`, `IHL (Internet Header Length)`, `TTL (Time to Live)`, `MSS (Maximum Segment Size)`, `CIDR (Classless Inter-Domain Routing)`, `VLSM (Variable Length Subnet Mask)`, `DHCP (Dynamic Host Configuration Protocol)`) **wajib ditulis kepanjangannya saat pertama kali muncul**.
  - **Ketelitian Byte Header pada Hitungan Payload & Fragmentasi:** Untuk materi jaringan/protokol, jelaskan dengan cermat perbedaan batas lapisan (`Frame L2`, `Header IP = IHL × 4 byte`, `Header TCP/UDP`, vs `Data Aplikasi`), serta tekankan bahwa pada fragmentasi, *MTU wajib dikurangi panjang Header IP terlebih dahulu sebelum dibulatkan ke kelipatan 8 byte*, dan tiap fragmen membawa salinan *Header IP* sendiri sementara *Header Transport* hanya berada di fragmen pertama.
  - **JANGAN menjelaskan semuanya!** Pangkas topik pinggiran, sub-rincian minor, atau trivia slide (mis. detail protokol sekunder seperti MPLS-TE, daftar panjang puluhan nama *tools*/serangan minor, atau daftar lengkap 15 *field* pesan yang jarang dihitung). Sebutkan seperlunya dalam 1 frasa singkat atau lewati demi keterbacaan materi inti.
- **Aturan Keterbacaan & Ruang Bernapas (*Anti-Wall-of-Text*):**
  - Gunakan poin pendek **maksimal 1–2 baris per butir**; hindari paragraf padat yang panjang di dalam kolom sempit.
  - Pecah langkah contoh soal ke baris-baris terpisah atau sub-butir singkat (`Diketahui -> Hitung -> Hasil`) agar mudah diikuti sekilas, jangan menumpuk 2–3 contoh di dalam satu kotak paragraf rapat.
  - **Jangan memaksa memenuhi setiap milimeter halaman terakhir:** biarkan ada ruang putih (*whitespace*) alami agar mata tidak lelah.
- **MATERI MURNI SAJA — Dilarang Label Meta/Ujian:**
  - **DILARANG** menulis frasa/label seperti `"Jebakan UAS"`, `"Jebakan Ujian"`, `"Jebakan:"`, `"Tips Ujian"`, `"Wajib Hafal"`, `"Hafalan:"`, atau nomor slide/halaman sumber (`hlm. 17`, `slide 24`).
  - Gunakan kotak `> **Contoh:** ...` atau `> **Aturan:** ...` secara selektif (hanya untuk contoh/aturan kunci agar tidak membanjiri halaman).
- **Tabel & Rumus Ringkas:**
  - Tabel maksimal **2–4 kolom ringkas** dengan *header* singkat.
  - Rumus blok `$$...$$` ditulis per baris pendek (susun vertikal dengan `\begin{aligned}` bila ada $>1$ rumus agar tidak melebar keluar kolom).

---

## 3. Ekspor PDF & Verifikasi Visual Wajib

Jalankan `export_pdf.py`:

```sh
python3 /lokasi/summarizer-md/scripts/export_pdf.py "Nama-cheatsheet.md"
```

**Wajib cek batas halaman & kenyamanan baca:**
1. Jalankan `pdfinfo "Nama-cheatsheet.pdf"` untuk memastikan `Pages:` sesuai target (bila meluber ke halaman berlebih, pangkas poin sekunder—**bukan** dengan memadatkan kalimat jadi tembok teks).
2. Render seluruh halaman dengan `pdftoppm -png -r 150` dan periksa secara visual bahwa:
   - Palet netral bersih (tidak penuh blok warna biru yang membuat pusing).
   - Teks dan tabel terasa lega, mudah dipindai sekilas, tidak ada rumus/tabel yang meluber keluar batas kolom, dan fokus pada inti materi + contoh kunci.
   - Serahkan tautan `.md` dan `.pdf` kepada pengguna.
