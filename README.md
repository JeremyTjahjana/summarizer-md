<div align="center">

<img src="skills/summarizer-md/assets/logo.svg" width="96" height="96" alt="Logo Summarizer MD">

# Summarizer MD

**Academic Agent Skill Suite untuk mengubah materi kuliah, lembar soal, dan paper ilmiah menjadi Markdown & PDF siap cetak.**

[![Agent Skills](https://img.shields.io/badge/Agent_Skills-5_Skills_Suite-6366f1?style=flat-square)](https://agentskills.io/specification)
[![Output: Markdown](https://img.shields.io/badge/Markdown-GFM-0f172a?style=flat-square&logo=markdown&logoColor=white)](#struktur-file-hasil)
[![Output: PDF](https://img.shields.io/badge/PDF-Typst_(3_Templates)-dc2626?style=flat-square&logo=adobeacrobatreader&logoColor=white)](#template--tema-pdf)
[![Pandoc](https://img.shields.io/badge/Pandoc-Required-2563eb?style=flat-square)](https://pandoc.org/installing.html)
[![Python 3](https://img.shields.io/badge/Python-3.x-3776ab?style=flat-square&logo=python&logoColor=white)](https://www.python.org/downloads/)
[![Agents](https://img.shields.io/badge/Agents-Antigravity_%7C_Claude_Code_%7C_Codex_%7C_OpenCode-16a34a?style=flat-square)](#download-skill)

</div>

---

Repositori ini berisi paket **Agent Skill** akademik (format [Agent Skills](https://agentskills.io/specification) sekaligus bundel **Antigravity Plugin**) untuk **Antigravity**, **Claude Code**, **Codex**, dan **OpenCode**. Setiap skill menyesuaikan gaya penulisan secara otomatis antara mata kuliah **Hitungan & Algoritma** (Ilmu Komputer, Matematika, Fisika, Teknik) dan **Hafalan & Mekanisme** (Biologi, Kedokteran, Farmasi, Hukum, Sosial), lalu merendernya menjadi **Markdown** yang mudah diedit dan **PDF siap cetak**.

## Contoh Tampilan

Hasil ekspor PDF menggunakan template Typst dengan daftar isi klikabel, kotak *callout* beraksen, tabel terstruktur, jarak baris yang lega, serta penurunan rumus bertingkat rata tengah (`aligned`):

| Daftar isi & struktur bab | Penurunan rumus bertingkat | Tabel kontribusi & inferensi |
| :---: | :---: | :---: |
| <img src="docs/screenshots/preview-1-daftar-isi.png" alt="Contoh halaman 1: judul, daftar isi, dan tabel peluang" width="280"> | <img src="docs/screenshots/preview-2-rumus-langkah.png" alt="Contoh halaman 2: penurunan rumus bertingkat rata tengah" width="280"> | <img src="docs/screenshots/preview-3-tabel-inferensi.png" alt="Contoh halaman 4: tabel kontribusi dan perhitungan Bayes" width="280"> |

## Skill & Commands yang Tersedia

| Skill | Command (`/`) | Fungsi Utama | Template PDF |
| :--- | :--- | :--- | :--- |
| **[`summarizer-md`](skills/summarizer-md/SKILL.md)** | `/summarizer-md` | Merangkum PDF/PPTX kuliah menjadi buku catatan belajar lengkap (adaptif gaya **Hitungan/CS** vs **Hafalan/Biologi**) beserta diagram SVG. | `catatan` |
| **[`pembahasan`](skills/pembahasan/SKILL.md)** | `/pembahasan` | Membahas lembar soal hitungan, konsep, atau pilihan ganda langkah demi langkah secara runtut. | `catatan` |
| **[`cheatsheet`](skills/cheatsheet/SKILL.md)** | `/cheatsheet` | Membuat lembar contekan resmi ujian (*open-sheet*) **2 halaman A4 landscape (4 kolom, tema netral `monochrome`)** berfokus pada inti materi tiap bab, kepanjangan singkatan, & contoh hitungan. | `cheatsheet` |
| **[`tryout`](skills/tryout/SKILL.md)** | `/tryout` | Membuat paket simulasi ujian utuh: menghasilkan **2 PDF terpisah** (`Tryout-Soal.pdf` bersih + `Tryout-Pembahasan.pdf` lengkap dengan rubrik poin). | `ujian` & `catatan` |
| **[`bedah-paper`](skills/bedah-paper/SKILL.md)** | `/bedah-paper` | Membedah kritis jurnal/paper ilmiah atau matriks literatur skripsi (*Research Gap, Metodologi, Tabel Hasil, Limitasi, Ide Riset, BibTeX*). | `catatan` |

> **Catatan:** Seluruh skill berbagi skrip ekspor & template PDF milik `summarizer-md`. Selalu sertakan **`summarizer-md`** saat mengunduh skill lainnya.

---

## Download Skill

### Cara 1: Via GitHub CLI (Direkomendasikan)

Membutuhkan [GitHub CLI (`gh`)](https://cli.github.com/manual/gh_skill_install). Gunakan `--scope user` untuk memasang secara global di semua folder (atau `--scope project` untuk proyek aktif saja). Anda bisa memasang kelima skill sekaligus atau memilih yang dibutuhkan:

#### Antigravity
```sh
for s in summarizer-md pembahasan cheatsheet tryout bedah-paper; do
  gh skill install JeremyTjahjana/summarizer-md "$s" --agent antigravity --scope user
done
```
*(Untuk Antigravity CLI atau 2.0, ganti `--agent antigravity` dengan `antigravity-cli` atau `antigravity2.0`. Repo ini juga memuat `plugin.json` sehingga bisa langsung dipasang sebagai satu bundel plugin di `~/.gemini/config/plugins/summarizer-md`.)*

#### Claude Code
```sh
for s in summarizer-md pembahasan cheatsheet tryout bedah-paper; do
  gh skill install JeremyTjahjana/summarizer-md "$s" --agent claude-code --scope user
done
```

#### Codex
```sh
for s in summarizer-md pembahasan cheatsheet tryout bedah-paper; do
  gh skill install JeremyTjahjana/summarizer-md "$s" --agent codex --scope user
done
```

#### OpenCode
```sh
for s in summarizer-md pembahasan cheatsheet tryout bedah-paper; do
  gh skill install JeremyTjahjana/summarizer-md "$s" --agent opencode --scope user
done
```

### Cara 2: Download Manual (Tanpa `gh` CLI)

Clone repositori ini (atau unduh lewat **Code → Download ZIP** di GitHub), lalu salin folder skill ke direktori skill agen Anda:

```sh
git clone https://github.com/JeremyTjahjana/summarizer-md.git
mkdir -p ~/.agents/skills
cp -r summarizer-md/skills/* ~/.agents/skills/
```

Sesuaikan folder tujuan dengan agen yang dipakai:
- **Antigravity (Skills)**: `~/.agents/skills/` (global) atau `.agents/skills/` (per proyek)
- **Antigravity (Plugin Bundle)**: `cp -r summarizer-md ~/.gemini/config/plugins/summarizer-md`
- **Claude Code**: `~/.claude/skills/`
- **Codex**: `~/.codex/skills/`

---

## Cara Pakai & Daftar Commands

### Ringkasan Pemanggilan per Agen

| Agen | Nilai `--agent` | Cara Panggil Skill |
| :--- | :--- | :--- |
| **Antigravity** | `antigravity` | `/summarizer-md`, `/pembahasan`, `/cheatsheet`, `/tryout`, `/bedah-paper` |
| **Claude Code** | `claude-code` | `/summarizer-md`, `/pembahasan`, `/cheatsheet`, `/tryout`, `/bedah-paper` |
| **Codex** | `codex` | `$summarizer-md`, `$pembahasan`, `$cheatsheet`, `$tryout`, `$bedah-paper` |
| **OpenCode** | `opencode` | `Gunakan skill <nama-skill>` |

### Contoh Penggunaan Tiap Command

1. **Merangkum Materi Kuliah (`/summarizer-md`)** — otomatis menyesuaikan gaya mata kuliah (**Campuran** *(rekomendasi)*, **Hitungan & Algoritma**, atau **Hafalan & Biologi**) dan tingkat kedalaman (**Ringkas**, **Detailed**, atau **In-Depth**):
   ```text
   /summarizer-md rangkum PDF kuliah terlampir menjadi catatan belajar dan PDF. Tanpa soal.
   ```
   *(Opsi latihan yang tersedia: `Tanpa soal`, `Esai saja`, `Pilihan ganda saja`, atau `Esai dan pilihan ganda`.)*

2. **Membuat Cheatsheet Ujian 2 Halaman 4 Kolom (`/cheatsheet`)**:
   ```text
   /cheatsheet buatkan lembar contekan ujian 2 halaman A4 landscape (4 kolom) dari materi terlampir.
   ```

3. **Membahas Lembar Soal (`/pembahasan`)**:
   ```text
   /pembahasan bahas semua soal di PDF ini langkah demi langkah menjadi Markdown dan PDF.
   ```

4. **Membuat Paket Simulasi Ujian (`/tryout`)**:
   ```text
   /tryout buatkan simulasi UAS 100 menit (10 PG + 4 Esai) dari materi ini beserta PDF pembahasan & rubriknya.
   ```

5. **Membedah Jurnal / Paper Ilmiah (`/bedah-paper`)**:
   ```text
   /bedah-paper bedah paper terlampir secara kritis lengkap dengan diagram alur metode, tabel hasil, dan BibTeX.
   ```

### Struktur File Hasil

- **`<nama-catatan>.md`** — File Markdown bersih (tanpa gangguan nomor halaman slide) yang siap diedit kapan saja.
- **`<nama-catatan>.pdf`** — PDF siap cetak dengan tata letak sesuai template (`catatan`, `cheatsheet`, atau `ujian`).
- **`<nama-catatan>-assets/`** — Folder diagram SVG (muncul jika dokumen memuat ilustrasi). **Simpan folder ini sejajar dengan file `.md`** agar gambar tetap tampil saat diekspor ulang.

---

## Template & Tema PDF

Ekspor PDF dijalankan otomatis oleh skill, namun Anda juga dapat mengatur tampilan lewat YAML frontmatter di berkas `.md` atau bendera CLI saat mencetak ulang secara manual:

| Template (`--template`) | Kegunaan | Opsi YAML Tambahan |
| :--- | :--- | :--- |
| `catatan` *(default)* | Buku catatan belajar, pembahasan soal, & review paper (1 kolom lega + Daftar Isi klikabel). | `running-title`, `year`, `author` |
| `cheatsheet` | Lembar ringkasan ujian 4 kolom tanpa Daftar Isi (pas 2 halaman A4 landscape, bersih & lapang). | `columns: 4` *(default)*, `landscape: true` *(default)*, `theme: "monochrome"` *(default)* |
| `ujian` | Lembar soal simulasi ujian dengan kotak identitas durasi, mata kuliah, & total poin. | `course`, `duration`, `total-points`, `exam-note` |

**Pilihan Tema Warna (`theme` di YAML atau `--theme` di CLI):**
- `classic-blue` *(default untuk `catatan` & `ujian`)* — aksen biru akademik klasik.
- `emerald` — aksen hijau zamrud segar (cocok untuk Biologi/Sains Alam).
- `monochrome` *(default untuk `cheatsheet`)* — hitam-putih kontras tinggi, netral ramah mata, hemat tinta & ramah fotokopi.

```sh
# Cetak ulang Markdown secara manual (otomatis membaca template & theme dari YAML):
python3 ~/.agents/skills/summarizer-md/scripts/export_pdf.py "catatan.md"

# Override tema atau template lewat CLI (mis. versi fotokopi hitam-putih):
python3 ~/.agents/skills/summarizer-md/scripts/export_pdf.py "catatan.md" --theme monochrome -o "catatan-bw.pdf"
```

---

## Prasyarat (Dependencies)

| Alat | Status | Kegunaan |
| :--- | :--- | :--- |
| [Python 3](https://www.python.org/downloads/) | Wajib | Menjalankan skrip `export_pdf.py` dan `ingest.py`. |
| [Pandoc](https://pandoc.org/installing.html) | Wajib | Mengonversi Markdown + rumus LaTeX ke format Typst. |
| [Typst CLI](https://github.com/typst/typst#installation) | Wajib | Merender template `.typ` menjadi PDF (termasuk *font fallback* simbol bawaan). |
| [Poppler](https://poppler.freedesktop.org/) | Opsional | Utilitas inspeksi & verifikasi visual PDF (`pdfinfo`, `pdftotext`, `pdftoppm`). |
| [LibreOffice](https://www.libreoffice.org/download/) | Opsional | Konversi otomatis `.ppt`/`.pptx`/`.docx` ke PDF melalui `ingest.py`. |
| [GitHub CLI (`gh`)](https://cli.github.com/) | Opsional | Download skill cepat via `gh skill install`. |

*(Jika salah satu alat belum terpasang, agen biasanya dapat membantu memasangnya selama lingkungan Anda mengizinkan.)*

---

## Kontributor

- **Kemas Adirangga Nayar** — referensi gaya catatan belajar dan tata letak PDF.
