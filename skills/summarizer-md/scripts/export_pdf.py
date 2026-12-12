#!/usr/bin/env python3
"""Render study-note Markdown using the bundled Typst template."""

import argparse
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory


TEMPLATE = Path(__file__).resolve().parents[1] / "assets" / "catatan.typ"
MARKDOWN = "gfm+tex_math_dollars+yaml_metadata_block-raw_html"
SECTION_NUMBER = re.compile(r"^\d+\.(?:\d+\.?)*\s")
CONTENTS_TITLES = {"daftar isi", "table of contents"}


def walk(value):
    if isinstance(value, list):
        for item in value:
            yield from walk(item)
    elif isinstance(value, dict) and "t" in value:
        yield value
        yield from walk(value.get("c"))


def plain_text(value):
    return "".join(
        node["c"] if node["t"] in {"Str", "MetaString"} else " "
        for node in walk(value)
        if node["t"] in {"Str", "MetaString", "Space", "SoftBreak"}
    ).strip()


def normalize_document(document, default_title):
    blocks = document["blocks"]
    metadata = {
        key: value for key, value in document["meta"].items()
        if key in {"author", "lang", "running-title", "title", "year"}
    }
    document["meta"] = metadata
    language = plain_text(metadata.get("lang")).split("-", 1)[0].lower()
    metadata["lang"] = {"t": "MetaString", "c": language if re.fullmatch(r"[a-z]{2,3}", language) else "id"}

    if blocks and blocks[0]["t"] == "Header":
        level, _, title = blocks[0]["c"]
        heading = plain_text(title)
        if level == 1 and heading.casefold() not in CONTENTS_TITLES and not SECTION_NUMBER.match(heading):
            metadata.setdefault("title", {"t": "MetaInlines", "c": title})
            blocks.pop(0)

    metadata.setdefault("title", {"t": "MetaString", "c": default_title})

    # Replace only a leading Markdown contents list, before the first chapter.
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


def export(source, output):
    missing = [tool for tool in ("pandoc", "typst") if not shutil.which(tool)]
    if missing:
        raise ValueError("Dependensi ekspor PDF belum tersedia: " + ", ".join(missing))

    parsed = subprocess.run(
        ["pandoc", "-f", MARKDOWN, "-t", "json", str(source)],
        check=True, capture_output=True,
    )
    document = json.loads(parsed.stdout)
    normalize_document(document, source.stem)
    markup = subprocess.run(
        [
            "pandoc", "-f", "json", "-t", "typst", "--standalone",
            "--template", str(TEMPLATE), "--syntax-highlighting=none",
            "--fail-if-warnings",
        ],
        input=json.dumps(document).encode(), check=True, stdout=subprocess.PIPE,
    ).stdout

    # Stage the PDF beside the destination so a failed compile preserves an existing export.
    with TemporaryDirectory(prefix=".summarizer-md-", dir=output.parent) as scratch:
        rendered = Path(scratch) / "catatan.pdf"
        subprocess.run(
            ["typst", "compile", "--root", str(source.parent), "-", str(rendered)],
            input=markup, cwd=source.parent, check=True,
        )
        rendered.replace(output)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, help="Berkas Markdown sumber")
    parser.add_argument("-o", "--output", type=Path, help="Lokasi PDF hasil ekspor")
    args = parser.parse_args()
    source = args.source.resolve()
    output = (args.output or source.with_suffix(".pdf")).absolute()

    if not source.is_file():
        parser.error(f"Berkas sumber tidak ditemukan: {source}")
    if output.suffix.lower() != ".pdf" or output.resolve() == source:
        parser.error("Pilih keluaran .pdf yang berbeda dari berkas sumber.")
    try:
        export(source, output)
    except subprocess.CalledProcessError as error:
        if error.stderr:
            print(error.stderr.decode(errors="replace").strip(), file=sys.stderr)
        parser.exit(error.returncode or 1, f"Ekspor PDF gagal pada {error.cmd[0]}.\n")
    except (OSError, ValueError) as error:
        parser.exit(1, f"{error}\n")
    print(output)


if __name__ == "__main__":
    main()
