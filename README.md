<img src="skills/summarizer-md/assets/logo.svg" width="88" height="88" alt="Logo Summarizer MD">

# Summarizer MD

Ubah PDF atau PowerPoint menjadi catatan belajar Markdown dan PDF siap cetak.

## Langsung pakai

Lampirkan dokumen ke agen yang bisa menjalankan perintah, lalu kirim:

> Clone https://github.com/JeremyTjahjana/summarizer-md, baca `skills/summarizer-md/SKILL.md`, lalu jalankan $summarizer-md untuk PDF terlampir. Tanpa soal.

Ganti **tanpa soal** dengan **esai dan pilihan ganda**, **esai saja**, atau **pilihan ganda saja** sesuai kebutuhan. Hasilnya berupa Markdown yang bisa diedit dan PDF dengan daftar isi klikabel. Simpan folder aset bersama Markdown jika catatan memuat diagram.

## Pasang sekali

```sh
gh skill install JeremyTjahjana/summarizer-md summarizer-md --agent codex --scope user
```

| Agen | Nilai `--agent` | Cara memanggil |
|---|---|---|
| Codex | `codex` | `$summarizer-md Ringkas PDF ini. Tanpa soal.` |
| Claude Code | `claude-code` | `/summarizer-md Ringkas PDF ini. Tanpa soal.` |
| OpenCode | `opencode` | `Gunakan skill summarizer-md untuk PDF ini. Tanpa soal.` |

Agen lain dapat membaca [SKILL.md](skills/summarizer-md/SKILL.md) setelah clone. **Code → Download ZIP** di GitHub juga menyediakan salinan repo yang bisa diekstrak dan dibaca agen. Skill ini memakai format [Agent Skills](https://agentskills.io/specification). Instalasi sekali pakai perintah [GitHub CLI](https://cli.github.com/manual/gh_skill_install).

## Ekspor PDF

Skill menjalankan ekspor otomatis. Untuk mencetak ulang Markdown yang sudah diedit, jalankan dari folder hasil clone:

```sh
python3 skills/summarizer-md/scripts/export_pdf.py "catatan.md"
```

Ekspor memakai [Python 3](https://www.python.org/downloads/), [Pandoc](https://pandoc.org/installing.html) dengan writer Typst, dan [Typst CLI](https://github.com/typst/typst#installation). Untuk membaca PDF, skill bisa menggunakan pembaca PDF bawaan agen atau utilitas [Poppler](https://poppler.freedesktop.org/). [LibreOffice](https://www.libreoffice.org/download/) dipakai untuk konversi PowerPoint jika diperlukan. Jika alat belum ada, agen dapat membantu memasangnya di lingkungan yang mengizinkan.

## Kontributor

- **Kemas Adirangga Nayar** — referensi gaya catatan belajar dan tata letak PDF.
