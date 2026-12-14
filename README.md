<img src="skills/summarizer-md/assets/logo.svg" width="88" height="88" alt="Logo Summarizer MD">

# Summarizer MD

Ubah materi kuliah dan pembahasan soal menjadi Markdown yang bisa diedit dan PDF siap cetak.

## Contoh tampilan

Hasil ekspor PDF menggunakan template Typst dengan daftar isi klikabel, tabel terstruktur, jarak baris yang lega, serta penurunan rumus bertingkat rata tengah (`aligned`):

| Daftar isi & struktur bab | Penurunan rumus bertingkat | Tabel kontribusi & inferensi |
| :---: | :---: | :---: |
| <img src="docs/screenshots/preview-1-daftar-isi.png" alt="Contoh halaman 1: judul, daftar isi, dan tabel peluang" width="280"> | <img src="docs/screenshots/preview-2-rumus-langkah.png" alt="Contoh halaman 2: penurunan rumus bertingkat rata tengah" width="280"> | <img src="docs/screenshots/preview-3-tabel-inferensi.png" alt="Contoh halaman 4: tabel kontribusi dan perhitungan Bayes" width="280"> |

## Langsung pakai

Lampirkan dokumen ke agen yang bisa menjalankan perintah, lalu kirim:

> Clone https://github.com/JeremyTjahjana/summarizer-md, baca `skills/summarizer-md/SKILL.md`, lalu jalankan $summarizer-md untuk PDF terlampir. Tanpa soal.

Ganti **tanpa soal** dengan **esai dan pilihan ganda**, **esai saja**, atau **pilihan ganda saja** sesuai kebutuhan. Hasilnya berupa Markdown yang bisa diedit dan PDF dengan daftar isi klikabel. Simpan folder aset bersama Markdown jika catatan memuat diagram.

Untuk menjawab soal yang sudah ada, tempel soalnya atau lampirkan PDF atau gambar, lalu kirim:

> Clone https://github.com/JeremyTjahjana/summarizer-md, baca `skills/pembahasan/SKILL.md`, lalu gunakan $pembahasan untuk soal ini. Jelaskan langkahnya dan buatkan Markdown serta PDF.

## Pasang sekali

`pembahasan` memakai template PDF dari `summarizer-md`. Pasang kedua skill untuk memakai pembahasan di luar folder hasil clone. Jika `summarizer-md` sudah terpasang, cukup jalankan perintah kedua.

```sh
gh skill install JeremyTjahjana/summarizer-md summarizer-md --agent codex --scope user
gh skill install JeremyTjahjana/summarizer-md pembahasan --agent codex --scope user
```

| Agen | Nilai `--agent` | Ringkasan | Pembahasan soal |
|---|---|---|---|
| Codex | `codex` | `$summarizer-md` | `$pembahasan` |
| Claude Code | `claude-code` | `/summarizer-md` | `/pembahasan` |
| OpenCode | `opencode` | `Gunakan skill summarizer-md` | `Gunakan skill pembahasan` |

Agen lain bisa membaca instruksi [summarizer-md](skills/summarizer-md/SKILL.md) atau [pembahasan](skills/pembahasan/SKILL.md) dari hasil clone. **Code → Download ZIP** di GitHub juga menyediakan salinan repo. Kedua skill memakai format [Agent Skills](https://agentskills.io/specification). Perintah instalasi menggunakan [GitHub CLI](https://cli.github.com/manual/gh_skill_install).

## Ekspor PDF

Skill menjalankan ekspor otomatis. Untuk mencetak ulang Markdown yang sudah diedit, jalankan dari folder hasil clone:

```sh
python3 skills/summarizer-md/scripts/export_pdf.py "catatan.md"
```

Ekspor memakai [Python 3](https://www.python.org/downloads/), [Pandoc](https://pandoc.org/installing.html) dengan writer Typst, dan [Typst CLI](https://github.com/typst/typst#installation). Untuk membaca PDF, skill bisa menggunakan pembaca PDF bawaan agen atau utilitas [Poppler](https://poppler.freedesktop.org/). [LibreOffice](https://www.libreoffice.org/download/) dipakai untuk konversi PowerPoint jika diperlukan. Jika alat belum ada, agen dapat membantu memasangnya di lingkungan yang mengizinkan.

## Kontributor

- **Kemas Adirangga Nayar** — referensi gaya catatan belajar dan tata letak PDF.
