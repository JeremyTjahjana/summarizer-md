#!/usr/bin/env python3
"""Inspect PDFs or convert PPT/PPTX/DOC/DOCX to PDF for structured course summarization."""

import argparse
from collections import Counter, defaultdict
import json
from pathlib import Path
import re
import shutil
import subprocess
import tempfile


OFFICE_SUFFIXES = {".ppt", ".pptx", ".doc", ".docx", ".odp", ".odt"}
PAGE_NUM_RE = re.compile(r"^(?:slide\s*)?\d+(?:\s*/\s*\d+)?$", re.IGNORECASE)
META_HEADLINE_RE = re.compile(
    r"^(?:outline|agenda|objectives?(?:\s*\(.*\))?|learning\s+outcomes?|tujuan(?:\s+modul|\s+pembelajaran)?|"
    r"readings?|additional\s+(?:readings?|materials?)|references?|daftar\s+pustaka|referensi|"
    r"revision\s*:|thank\s+you!?|terima\s+kasih!?)$",
    re.IGNORECASE,
)
VISUAL_CUE_RE = re.compile(
    r"\b(?:checksum|berapa|header|format|case\s+study|studi\s+kasus|complete\s+below|"
    r"exercise|latihan|quiz|ilustrasi|illustration|diagram|topologi|topology)\b",
    re.IGNORECASE,
)


def convert_office_to_pdf(source: Path, out_dir: Path) -> Path:
    soffice = shutil.which("libreoffice") or shutil.which("soffice")
    if not soffice:
        raise RuntimeError("LibreOffice ('libreoffice'/'soffice') diperlukan untuk mengonversi berkas Office ke PDF.")
    out_dir.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="lo-profile-") as profile_dir:
        profile_uri = Path(profile_dir).as_uri()
        subprocess.run(
            [
                soffice,
                f"-env:UserInstallation={profile_uri}",
                "--headless",
                "--convert-to",
                "pdf",
                "--outdir",
                str(out_dir),
                str(source),
            ],
            check=True,
            capture_output=True,
        )
    pdf_path = out_dir / (source.stem + ".pdf")
    if not pdf_path.is_file():
        raise RuntimeError(f"Gagal menghasilkan PDF dari {source.name}")
    return pdf_path


def parse_pdfinfo(pdf_path: Path) -> dict:
    info = {"pages": 0, "title": ""}
    if not shutil.which("pdfinfo"):
        return info
    res = subprocess.run(["pdfinfo", str(pdf_path)], capture_output=True, text=True)
    if res.returncode != 0:
        return info
    for line in res.stdout.splitlines():
        if ":" not in line:
            continue
        k, v = line.split(":", 1)
        k, v = k.strip().lower(), v.strip()
        if k == "pages" and v.isdigit():
            info["pages"] = int(v)
        elif k == "title":
            info["title"] = v
    return info


def detect_content_image_pages(pdf_path: Path, total_pages: int) -> set[int]:
    """Return 1-based page numbers containing non-template embedded images (>=180x100 px)."""
    if not shutil.which("pdfimages"):
        return set()
    res = subprocess.run(["pdfimages", "-list", str(pdf_path)], capture_output=True, text=True)
    if res.returncode != 0:
        return set()

    obj_pages: dict[str, set[int]] = defaultdict(set)
    candidates: list[tuple[int, int, int, str]] = []
    for ln in res.stdout.splitlines()[2:]:
        parts = ln.split()
        if len(parts) < 12 or parts[2] == "smask":
            continue
        if not (parts[0].isdigit() and parts[3].isdigit() and parts[4].isdigit()):
            continue
        page_num = int(parts[0])
        width = int(parts[3])
        height = int(parts[4])
        obj_id = parts[10]
        obj_pages[obj_id].add(page_num)
        candidates.append((page_num, width, height, obj_id))

    repeat_limit = max(5, int(0.10 * total_pages)) if total_pages >= 8 else total_pages + 1
    content_pages = {
        page_num
        for page_num, width, height, obj_id in candidates
        if width >= 180 and height >= 100 and len(obj_pages[obj_id]) < repeat_limit
    }
    return content_pages


def pick_headline(clean_lines: list[str], fallback_lines: list[str], max_chars: int) -> str:
    source = clean_lines or fallback_lines
    if not source:
        return ""
    first = source[0]
    if len(first) <= 4 and len(source) > 1:
        first = f"{first} — {source[1]}"
    return first[:max_chars]


def inspect_pdf_pages(pdf_path: Path, max_preview_chars: int = 100) -> dict:
    meta = parse_pdfinfo(pdf_path)
    pages_summary = []
    sparse_pages = []
    must_render_pages = []
    boilerplate_lines: set[str] = set()
    substantive_count = 0

    raw_pages: list[str] = []
    if shutil.which("pdftotext"):
        res = subprocess.run(["pdftotext", str(pdf_path), "-"], capture_output=True, text=True)
        if res.returncode == 0:
            raw_pages = res.stdout.split("\f")
            if raw_pages and raw_pages[-1] == "":
                raw_pages.pop()
            if not meta["pages"]:
                meta["pages"] = len(raw_pages)

    total_pages = meta["pages"] or len(raw_pages)
    content_image_pages = detect_content_image_pages(pdf_path, total_pages)

    if raw_pages:
        per_page_lines: list[list[str]] = []
        line_freq: Counter[str] = Counter()
        for page_txt in raw_pages:
            lines = [re.sub(r"\s+", " ", ln).strip() for ln in page_txt.splitlines() if ln.strip()]
            per_page_lines.append(lines)
            if total_pages >= 6:
                for unique_ln in set(lines):
                    if not PAGE_NUM_RE.match(unique_ln):
                        line_freq[unique_ln] += 1

        if total_pages >= 6:
            boiler_threshold = max(5, int(0.12 * total_pages))
            boilerplate_lines = {ln for ln, cnt in line_freq.items() if cnt >= boiler_threshold}

        for idx, lines in enumerate(per_page_lines, start=1):
            raw_chars = sum(len(ln) for ln in lines)
            clean_lines = [
                ln for ln in lines if ln not in boilerplate_lines and not PAGE_NUM_RE.match(ln)
            ]
            net_chars = sum(len(ln) for ln in clean_lines)
            has_img = idx in content_image_pages
            headline = pick_headline(clean_lines, lines, max_preview_chars)
            clean_joined = " ".join(clean_lines)

            if net_chars < 40:
                sparse_pages.append(idx)

            needs_visual = (
                net_chars < 60
                or (has_img and net_chars < 240)
                or (has_img and net_chars < 420 and bool(VISUAL_CUE_RE.search(clean_joined)))
            )
            if needs_visual:
                must_render_pages.append(idx)

            first_clean = clean_lines[0] if clean_lines else ""
            is_meta_slide = (net_chars < 45 and not has_img) or (
                net_chars < 220 and bool(META_HEADLINE_RE.match(first_clean))
            )
            if not is_meta_slide:
                substantive_count += 1

            pages_summary.append(
                {
                    "page": idx,
                    "chars": raw_chars,
                    "net_chars": net_chars,
                    "has_content_image": has_img,
                    "must_render": needs_visual,
                    "headline": headline,
                }
            )

    if substantive_count <= 45:
        recommended_passes = "1 tahap (materi ringkas/1-2 topik)"
    elif substantive_count <= 110:
        recommended_passes = "2 tahap via Append (materi menengah, ~3-4 bab)"
    else:
        recommended_passes = "Multi-pass bertahap per 1-2 bab via Append (bundel besar, cegah pemotongan batas token)"

    return {
        "source": str(pdf_path),
        "pages": total_pages,
        "substantive_pages": substantive_count,
        "boilerplate_lines_stripped": len(boilerplate_lines),
        "title": meta["title"],
        "visual_or_scan_pages": sparse_pages,
        "must_render_pages": must_render_pages,
        "content_image_pages": sorted(content_image_pages),
        "recommended_authoring_mode": recommended_passes,
        "page_headlines": pages_summary,
    }


def format_page_list(pages: list[int], limit: int = 80) -> str:
    if not pages:
        return "-"
    shown = ", ".join(map(str, pages[:limit]))
    if len(pages) > limit:
        shown += f" ... (+{len(pages) - limit} lainnya)"
    return shown


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, help="Berkas PDF, PPT/PPTX, atau DOC/DOCX")
    parser.add_argument(
        "--convert-dir",
        type=Path,
        help="Folder tujuan PDF sementara bila input berupa PPTX/DOCX (default: folder temp)",
    )
    parser.add_argument("--json", action="store_true", help="Tampilkan ringkasan dalam format JSON")
    args = parser.parse_args()

    source = args.source.resolve()
    if not source.is_file():
        parser.error(f"Berkas tidak ditemukan: {source}")

    try:
        pdf_path = source
        if source.suffix.lower() in OFFICE_SUFFIXES:
            target_dir = (args.convert_dir or Path(tempfile.mkdtemp(prefix="summarizer-ingest-"))).resolve()
            pdf_path = convert_office_to_pdf(source, target_dir)

        report = inspect_pdf_pages(pdf_path)
        report["original_source"] = str(source)
    except Exception as exc:
        parser.exit(1, f"Gagal memeriksa dokumen: {exc}\n")

    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        print(f"Sumber asli        : {report['original_source']}")
        print(f"Berkas PDF         : {report['source']}")
        print(
            f"Total halaman      : {report['pages']} "
            f"(estimasi hal. materi bersih: {report['substantive_pages']}, "
            f"boilerplate diabaikan: {report['boilerplate_lines_stripped']} baris)"
        )
        print(f"Saran penulisan    : {report['recommended_authoring_mode']}")
        if report["must_render_pages"]:
            print(
                f"Wajib cek visual   : {len(report['must_render_pages'])} hal. "
                f"(diagram/header/soal gambar/scan -> render pdftoppm): "
                f"{format_page_list(report['must_render_pages'])}"
            )
        print("\nRingkasan judul & kepadatan tiap halaman:")
        for item in report["page_headlines"]:
            label = item["headline"] or "[halaman gambar/scan/kosong]"
            flags = []
            if item["has_content_image"]:
                flags.append("IMG")
            if item["must_render"]:
                flags.append("RENDER")
            tag = f" [{','.join(flags)}]" if flags else ""
            print(f"  [{item['page']:>3}] ({item['net_chars']:>4} net chr){tag:<13} {label}")


if __name__ == "__main__":
    main()
