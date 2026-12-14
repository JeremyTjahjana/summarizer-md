<div align="center">

<img src="skills/summarizer-md/assets/logo.svg" width="96" height="96" alt="Logo Summarizer MD">

# Summarizer MD

**Agent Skill untuk mengubah materi kuliah dan lembar soal menjadi catatan Markdown & PDF siap cetak.**

[![Agent Skills](https://img.shields.io/badge/Agent_Skills-Compatible-6366f1?style=flat-square)](https://agentskills.io/specification)
[![Output: Markdown](https://img.shields.io/badge/Markdown-GFM-0f172a?style=flat-square&logo=markdown&logoColor=white)](#struktur-file-hasil)
[![Output: PDF](https://img.shields.io/badge/PDF-Typst-dc2626?style=flat-square&logo=adobeacrobatreader&logoColor=white)](#ekspor-ulang-pdf-secara-manual)
[![Pandoc](https://img.shields.io/badge/Pandoc-Required-2563eb?style=flat-square)](https://pandoc.org/installing.html)
[![Python 3](https://img.shields.io/badge/Python-3.x-3776ab?style=flat-square&logo=python&logoColor=white)](https://www.python.org/downloads/)
[![Agents](https://img.shields.io/badge/Agents-Antigravity_%7C_Claude_Code_%7C_Codex_%7C_OpenCode-16a34a?style=flat-square)](#download-skill)

`agent-skill` · `summarizer` · `markdown` · `pdf` · `typst` · `study-notes` · `antigravity` · `claude-code` · `codex` · `opencode`

</div>

---

Repositori ini berisi **Agent Skill** (format [Agent Skills](https://agentskills.io/specification)) yang dirancang untuk dipasang ke AI coding agent seperti **Antigravity**, **Claude Code**, **Codex**, dan **OpenCode**. Setelah skill diunduh, agen dapat langsung merangkum materi kuliah (PDF, handout scan, PowerPoint) atau membahas soal menjadi file **Markdown** yang rapi dan **PDF siap cetak** dengan daftar isi klikabel.

## Contoh Tampilan

Hasil ekspor PDF menggunakan template Typst dengan daftar isi klikabel, tabel terstruktur, jarak baris yang lega, serta penurunan rumus bertingkat rata tengah (`aligned`):

| Daftar isi & struktur bab | Penurunan rumus bertingkat | Tabel kontribusi & inferensi |
| :---: | :---: | :---: |
| <img src="docs/screenshots/preview-1-daftar-isi.png" alt="Contoh halaman 1: judul, daftar isi, dan tabel peluang" width="280"> | <img src="docs/screenshots/preview-2-rumus-langkah.png" alt="Contoh halaman 2: penurunan rumus bertingkat rata tengah" width="280"> | <img src="docs/screenshots/preview-3-tabel-inferensi.png" alt="Contoh halaman 4: tabel kontribusi dan perhitungan Bayes" width="280"> |

## Skill yang Tersedia

| Skill | Fungsi | File Instruksi |
| :--- | :--- | :--- |
| **`summarizer-md`** | Merangkum PDF, handout scan, atau PowerPoint menjadi catatan belajar terstruktur (Markdown + PDF) beserta diagram SVG jika diperlukan. | [`skills/summarizer-md/SKILL.md`](skills/summarizer-md/SKILL.md) |
| **`pembahasan`** | Menjawab dan membahas soal hitungan, konsep, atau pilihan ganda secara bertahap menjadi Markdown + PDF. | [`skills/pembahasan/SKILL.md`](skills/pembahasan/SKILL.md) |

> **Catatan:** Skill `pembahasan` menggunakan template PDF milik `summarizer-md`. Unduh **kedua skill** agar `pembahasan` dapat mengekspor PDF dari folder mana saja.

---

## Download Skill

### Cara 1: Via GitHub CLI (Direkomendasikan)

Membutuhkan [GitHub CLI (`gh`)](https://cli.github.com/manual/gh_skill_install) yang mendukung perintah `gh skill install`. Gunakan `--scope user` untuk mengunduh skill secara global (aktif di semua folder) atau `--scope project` untuk proyek saat ini saja.

#### Antigravity
```sh
gh skill install JeremyTjahjana/summarizer-md summarizer-md --agent antigravity --scope user
gh skill install JeremyTjahjana/summarizer-md pembahasan --agent antigravity --scope user
```
*(Untuk Antigravity CLI atau 2.0, ganti `--agent antigravity` dengan `antigravity-cli` atau `antigravity2.0` bila diperlukan.)*

#### Claude Code
```sh
gh skill install JeremyTjahjana/summarizer-md summarizer-md --agent claude-code --scope user
gh skill install JeremyTjahjana/summarizer-md pembahasan --agent claude-code --scope user
```

#### Codex
```sh
gh skill install JeremyTjahjana/summarizer-md summarizer-md --agent codex --scope user
gh skill install JeremyTjahjana/summarizer-md pembahasan --agent codex --scope user
```

#### OpenCode
```sh
gh skill install JeremyTjahjana/summarizer-md summarizer-md --agent opencode --scope user
gh skill install JeremyTjahjana/summarizer-md pembahasan --agent opencode --scope user
```

### Cara 2: Download Manual (Tanpa `gh` CLI)

Clone repositori ini (atau unduh lewat **Code → Download ZIP** di GitHub), lalu salin kedua folder skill ke direktori skill agen Anda:

```sh
git clone https://github.com/JeremyTjahjana/summarizer-md.git
mkdir -p ~/.agents/skills
cp -r summarizer-md/skills/summarizer-md summarizer-md/skills/pembahasan ~/.agents/skills/
```

Sesuaikan folder tujuan dengan agen yang dipakai:
- **Antigravity / standar Agent Skills**: `~/.agents/skills/` (global) atau `.agents/skills/` (per proyek)
- **Claude Code**: `~/.claude/skills/`
- **Codex**: `~/.codex/skills/`

---

## Cara Pakai & Daftar Commands

### Ringkasan Perintah per Agen

| Agen | Nilai `--agent` | Command Ringkasan | Command Pembahasan Soal |
| :--- | :--- | :--- | :--- |
| **Antigravity** | `antigravity` | `/summarizer-md` | `/pembahasan` |
| **Claude Code** | `claude-code` | `/summarizer-md` | `/pembahasan` |
| **Codex** | `codex` | `$summarizer-md` | `$pembahasan` |
| **OpenCode** | `opencode` | `Gunakan skill summarizer-md` | `Gunakan skill pembahasan` |

### 1. Merangkum Materi (`summarizer-md`)

Lampirkan PDF, scan handout, atau PowerPoint ke chat agen, lalu panggil skill sesuai prefix agen Anda (`/` untuk Antigravity & Claude Code, `$` untuk Codex):

```text
/summarizer-md rangkum PDF terlampir menjadi catatan belajar dan PDF. Tanpa soal.
```

**Opsi latihan soal yang bisa ditambahkan di prompt:**

| Opsi Prompt | Hasil di Catatan |
| :--- | :--- |
| `Tanpa soal` | Hanya rangkuman materi + contoh pembahasan dari sumber (tanpa bab latihan soal). |
| `Esai dan pilihan ganda` | Rangkuman materi + latihan soal esai dan pilihan ganda beserta kunci jawaban. |
| `Esai saja` | Rangkuman materi + latihan soal esai beserta pembahasan. |
| `Pilihan ganda saja` | Rangkuman materi + latihan soal pilihan ganda beserta kunci jawaban. |

### 2. Membahas Soal (`pembahasan`)

Tempel teks soal atau lampirkan PDF/gambar lembar soal, lalu kirim:

```text
/pembahasan bahas semua soal terlampir langkah demi langkah, buatkan Markdown dan PDF.
```

### Struktur File Hasil

- **`<nama-catatan>.md`** — File Markdown yang bisa Anda edit kapan saja.
- **`<nama-catatan>.pdf`** — PDF siap cetak dengan tata letak rapi dan daftar isi klikabel.
- **`<nama-catatan>-assets/`** — Folder diagram SVG (muncul jika catatan memuat ilustrasi). **Simpan folder ini sejajar dengan file `.md`** agar gambar tetap tampil saat diekspor ulang.

---

## Ekspor Ulang PDF secara Manual

Skill akan mengekspor PDF secara otomatis. Jika Anda mengedit file `.md` secara manual dan ingin mencetak ulang PDF-nya, jalankan:

```sh
# Dari folder hasil clone repo:
python3 skills/summarizer-md/scripts/export_pdf.py "catatan.md"

# Atau dari lokasi skill global (~/.agents/skills):
python3 ~/.agents/skills/summarizer-md/scripts/export_pdf.py "catatan.md"

# Menentukan nama/lokasi PDF output secara eksplisit:
python3 ~/.agents/skills/summarizer-md/scripts/export_pdf.py "catatan.md" -o "hasil.pdf"
```

---

## Prasyarat (Dependencies)

| Alat | Status | Kegunaan |
| :--- | :--- | :--- |
| [Python 3](https://www.python.org/downloads/) | Wajib | Menjalankan skrip `export_pdf.py`. |
| [Pandoc](https://pandoc.org/installing.html) | Wajib | Mengonversi Markdown + rumus LaTeX ke format Typst. |
| [Typst CLI](https://github.com/typst/typst#installation) | Wajib | Merender template `catatan.typ` menjadi PDF. |
| [Poppler](https://poppler.freedesktop.org/) | Opsional | Utilitas baca/render PDF (`pdftoppm`, `pdfinfo`) jika agen tidak punya pembaca PDF bawaan. |
| [LibreOffice](https://www.libreoffice.org/download/) | Opsional | Konversi file PowerPoint (`.ppt`/`.pptx`) ke PDF sebelum dirangkum. |
| [GitHub CLI (`gh`)](https://cli.github.com/) | Opsional | Download skill cepat via `gh skill install`. |

*(Jika salah satu alat belum terpasang, agen biasanya dapat membantu memasangnya selama lingkungan Anda mengizinkan.)*

---

## Kontributor

- **Kemas Adirangga Nayar** — referensi gaya catatan belajar dan tata letak PDF.
