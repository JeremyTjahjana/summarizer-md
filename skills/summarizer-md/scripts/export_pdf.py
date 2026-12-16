#!/usr/bin/env python3
"""Render study-note, cheatsheet, or exam Markdown using bundled Typst templates."""

import argparse
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory


ASSETS_DIR = Path(__file__).resolve().parents[1] / "assets"
TEMPLATES = {
    "catatan": ASSETS_DIR / "catatan.typ",
    "cheatsheet": ASSETS_DIR / "cheatsheet.typ",
    "ujian": ASSETS_DIR / "ujian.typ",
}
THEMES = {
    "classic-blue": {
        "accent-color": "225482",
        "panel-fill": "cae2f4",
        "callout-tint": "f2f7fb",
        "border-tint": "b8d4ea",
        "shadow-color": "8293a0",
    },
    "emerald": {
        "accent-color": "166534",
        "panel-fill": "dcfce7",
        "callout-tint": "f0fdf4",
        "border-tint": "bbf7d0",
        "shadow-color": "86a895",
    },
    "monochrome": {
        "accent-color": "1e293b",
        "panel-fill": "f1f5f9",
        "callout-tint": "fafafa",
        "border-tint": "cbd5e1",
        "shadow-color": "94a3b8",
    },
}
ALLOWED_META_KEYS = {
    "author",
    "columns",
    "course",
    "duration",
    "exam-note",
    "landscape",
    "lang",
    "running-title",
    "template",
    "theme",
    "title",
    "total-points",
    "year",
}
MARKDOWN = "gfm+tex_math_dollars+yaml_metadata_block-raw_html"
SECTION_NUMBER = re.compile(r"^\d+\.(?:\d+\.?)*\s")
CONTENTS_TITLES = {"daftar isi", "table of contents"}
MAX_AUTHOR_LEN = 78


def meta_str(value):
    return {"t": "MetaString", "c": str(value)}


def walk(value):
    if isinstance(value, list):
        for item in value:
            yield from walk(item)
    elif isinstance(value, dict) and "t" in value:
        yield value
        yield from walk(value.get("c"))


def plain_text(value):
    if isinstance(value, dict) and value.get("t") == "MetaBool":
        return "true" if value.get("c") else "false"
    return "".join(
        node["c"] if node["t"] in {"Str", "MetaString"} else " "
        for node in walk(value)
        if node["t"] in {"Str", "MetaString", "Space", "SoftBreak"}
    ).strip()


def normalize_document(document, default_title, cli_template=None, cli_theme=None, cli_columns=None, cli_landscape=False):
    blocks = document["blocks"]
    raw_meta = document.get("meta", {})
    metadata = {key: value for key, value in raw_meta.items() if key in ALLOWED_META_KEYS}
    document["meta"] = metadata

    language = plain_text(metadata.get("lang")).split("-", 1)[0].lower()
    metadata["lang"] = meta_str(language if re.fullmatch(r"[a-z]{2,3}", language) else "id")

    template_name = (cli_template or plain_text(metadata.get("template")) or "catatan").lower()
    if template_name not in TEMPLATES:
        raise ValueError(f"Template tidak dikenal: '{template_name}'. Pilih dari: {', '.join(TEMPLATES)}")

    default_theme = "monochrome" if template_name == "cheatsheet" else "classic-blue"
    theme_name = (cli_theme or plain_text(metadata.get("theme")) or default_theme).lower()
    if theme_name not in THEMES:
        raise ValueError(f"Tema tidak dikenal: '{theme_name}'. Pilih dari: {', '.join(THEMES)}")
    for key, hex_code in THEMES[theme_name].items():
        metadata[key] = meta_str(hex_code)

    default_cols = "4" if template_name == "cheatsheet" else "2"
    cols_raw = str(cli_columns or plain_text(metadata.get("columns")) or default_cols).strip()
    if cols_raw not in {"1", "2", "3", "4"}:
        raise ValueError(f"Jumlah kolom tidak valid: '{cols_raw}'. Gunakan 1, 2, 3, atau 4.")
    metadata["columns"] = meta_str(cols_raw)

    landscape_meta = plain_text(metadata.get("landscape")).lower()
    if cli_landscape:
        is_landscape = True
    elif landscape_meta:
        is_landscape = landscape_meta in {"true", "yes", "1"}
    else:
        is_landscape = template_name == "cheatsheet" and cols_raw == "4"
    metadata["landscape"] = meta_str("true" if is_landscape else "false")

    # Warn/trim overly long footer author strings so they do not wrap onto 2 lines.
    if "author" in metadata:
        author_txt = plain_text(metadata["author"])
        if len(author_txt) > MAX_AUTHOR_LEN:
            trimmed = author_txt[: MAX_AUTHOR_LEN - 1].rstrip() + "…"
            print(
                f"Catatan: metadata 'author' ({len(author_txt)} karakter) dipersingkat agar footer PDF tetap 1 baris.",
                file=sys.stderr,
            )
            metadata["author"] = meta_str(trimmed)

    if blocks and blocks[0]["t"] == "Header":
        level, _, title = blocks[0]["c"]
        heading = plain_text(title)
        if level == 1 and heading.casefold() not in CONTENTS_TITLES and not SECTION_NUMBER.match(heading):
            existing_title = plain_text(metadata.get("title"))
            if not existing_title or existing_title.casefold() == heading.casefold():
                metadata.setdefault("title", {"t": "MetaInlines", "c": title})
                blocks.pop(0)

    metadata.setdefault("title", meta_str(default_title))

    # Strip a leading Markdown TOC list before the first chapter.
    for index, block in enumerate(blocks[:-1]):
        if block["t"] != "Header":
            continue
        if plain_text(block["c"][2]).casefold() in CONTENTS_TITLES:
            listing = blocks[index + 1]
            links = [node["c"][2][0] for node in walk(listing) if node["t"] == "Link"]
            if listing["t"] in {"BulletList", "OrderedList"} and links and all(
                target.startswith("#") for target in links
            ):
                end = index + 2
                if end < len(blocks) and blocks[end]["t"] == "HorizontalRule":
                    end += 1
                del blocks[index:end]
        break

    return TEMPLATES[template_name]


def export(source, output, cli_template=None, cli_theme=None, cli_columns=None, cli_landscape=False):
    missing = [tool for tool in ("pandoc", "typst") if not shutil.which(tool)]
    if missing:
        raise ValueError("Dependensi ekspor PDF belum tersedia: " + ", ".join(missing))

    parsed = subprocess.run(
        ["pandoc", "-f", MARKDOWN, "-t", "json", str(source)],
        check=True,
        capture_output=True,
    )
    document = json.loads(parsed.stdout)
    template_path = normalize_document(
        document,
        source.stem,
        cli_template=cli_template,
        cli_theme=cli_theme,
        cli_columns=cli_columns,
        cli_landscape=cli_landscape,
    )
    markup = subprocess.run(
        [
            "pandoc",
            "-f",
            "json",
            "-t",
            "typst",
            "--standalone",
            "--template",
            str(template_path),
            "--syntax-highlighting=none",
            "--fail-if-warnings",
        ],
        input=json.dumps(document).encode(),
        check=True,
        stdout=subprocess.PIPE,
    ).stdout

    # Stage the PDF beside the destination so a failed compile preserves an existing export.
    with TemporaryDirectory(prefix=".summarizer-md-", dir=output.parent) as scratch:
        rendered = Path(scratch) / "catatan.pdf"
        subprocess.run(
            ["typst", "compile", "--root", str(source.parent), "-", str(rendered)],
            input=markup,
            cwd=source.parent,
            check=True,
        )
        rendered.replace(output)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, help="Berkas Markdown sumber")
    parser.add_argument("-o", "--output", type=Path, help="Lokasi PDF hasil ekspor")
    parser.add_argument(
        "-t",
        "--template",
        choices=tuple(TEMPLATES.keys()),
        help="Template tata letak PDF (default: dari YAML 'template' atau 'catatan')",
    )
    parser.add_argument(
        "--theme",
        choices=tuple(THEMES.keys()),
        help="Tema warna aksen PDF (default: dari YAML 'theme' atau 'classic-blue')",
    )
    parser.add_argument(
        "--columns",
        type=int,
        choices=(1, 2, 3, 4),
        help="Jumlah kolom untuk template cheatsheet (default: 4)",
    )
    parser.add_argument(
        "--landscape",
        action="store_true",
        help="Gunakan orientasi kertas landscape (khusus cheatsheet)",
    )
    args = parser.parse_args()
    source = args.source.resolve()
    output = (args.output or source.with_suffix(".pdf")).absolute()

    if not source.is_file():
        parser.error(f"Berkas sumber tidak ditemukan: {source}")
    if output.suffix.lower() != ".pdf" or output.resolve() == source:
        parser.error("Pilih keluaran .pdf yang berbeda dari berkas sumber.")
    try:
        export(
            source,
            output,
            cli_template=args.template,
            cli_theme=args.theme,
            cli_columns=args.columns,
            cli_landscape=args.landscape,
        )
    except subprocess.CalledProcessError as error:
        if error.stderr:
            print(error.stderr.decode(errors="replace").strip(), file=sys.stderr)
        parser.exit(error.returncode or 1, f"Ekspor PDF gagal pada {error.cmd[0]}.\n")
    except (OSError, ValueError) as error:
        parser.exit(1, f"{error}\n")
    print(output)


if __name__ == "__main__":
    main()
