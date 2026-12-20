"""Offline OCR (Tesseract) and PDF extraction (pdftotext + scanned-PDF OCR fallback)."""

from __future__ import annotations

import os
import shutil
import subprocess
import tempfile
import time
from pathlib import Path
from typing import Any

from . import config


def _tess_env() -> dict[str, str]:
    """Use project-local data/tessdata if present (lets eng+rus OCR work without root)."""
    env = os.environ.copy()
    local_tess = config.DATA_DIR / "tessdata"
    if local_tess.is_dir() and any(local_tess.glob("*.traineddata")):
        env["TESSDATA_PREFIX"] = str(local_tess)
    return env


def get_ocr_capabilities() -> dict[str, Any]:
    """Detect installed OCR and PDF CLI binaries plus Tesseract language packs."""
    tesseract_bin = shutil.which("tesseract")
    pdftotext_bin = shutil.which("pdftotext")
    pdftoppm_bin = shutil.which("pdftoppm")
    langs: list[str] = []

    if tesseract_bin:
        try:
            proc = subprocess.run(
                [tesseract_bin, "--list-langs"],
                env=_tess_env(),
                capture_output=True,
                text=True,
                timeout=5,
                check=False,
            )
            for line in (proc.stdout + "\n" + proc.stderr).splitlines():
                token = line.strip()
                if not token or token.lower().startswith("list of available"):
                    continue
                if " " not in token and len(token) <= 16:
                    langs.append(token)
        except Exception:
            pass

    return {
        "tesseract": bool(tesseract_bin),
        "pdftotext": bool(pdftotext_bin),
        "pdftoppm": bool(pdftoppm_bin),
        "languages": sorted(set(langs)),
        "has_eng": "eng" in langs,
        "has_rus": "rus" in langs,
    }


def resolve_tesseract_lang(requested: str, available: list[str]) -> str:
    """Filter requested Tesseract lang string (e.g. 'eng+rus') to installed packs."""
    if not available:
        return "eng"
    parts = [p.strip() for p in requested.replace(",", "+").split("+") if p.strip()]
    valid = [p for p in parts if p in available]
    if valid:
        return "+".join(dict.fromkeys(valid))
    if "eng" in available:
        return "eng"
    return available[0]


def run_ocr_image_bytes(
    image_bytes: bytes,
    lang: str = "eng+rus",
    psm: int = 3,
    suffix: str = ".png",
) -> dict[str, Any]:
    """
    Run native Tesseract OCR on raw image bytes.
    Defaults to PSM 3 (full A4 automatic page layout segmentation) and automatically
    falls back to PSM 6 if the image is a tight single-block crop with sparse output.
    """
    caps = get_ocr_capabilities()
    if not caps["tesseract"]:
        return {
            "ok": False,
            "error": "Tesseract OCR is not installed. Run ./setup.sh to install tesseract.",
            "text": "",
            "lang_used": "",
            "duration_ms": 0,
        }

    lang_used = resolve_tesseract_lang(lang, caps["languages"])
    psm_primary = psm if psm in {3, 4, 6, 11, 12} else 3

    def _run_once(tmp_path: str, mode: int) -> subprocess.CompletedProcess[str]:
        cmd = [
            "tesseract",
            tmp_path,
            "stdout",
            "-l",
            lang_used,
            "--oem",
            "1",
            "--psm",
            str(mode),
            "-c",
            "preserve_interword_spaces=1",
        ]
        return subprocess.run(cmd, env=_tess_env(), capture_output=True, text=True, timeout=60, check=False)

    t0 = time.monotonic()
    with tempfile.NamedTemporaryFile(suffix=suffix, delete=True) as tmp:
        tmp.write(image_bytes)
        tmp.flush()
        try:
            proc = _run_once(tmp.name, psm_primary)
            cleaned = _clean_ocr_text(proc.stdout) if proc.returncode == 0 else ""
            # Fallback to PSM 6 if full-page auto segmentation missed a tiny cropped snippet
            if proc.returncode == 0 and len(cleaned) < 25 and psm_primary != 6:
                proc2 = _run_once(tmp.name, 6)
                if proc2.returncode == 0:
                    cleaned2 = _clean_ocr_text(proc2.stdout)
                    if len(cleaned2) > len(cleaned):
                        cleaned = cleaned2
                        proc = proc2
        except subprocess.TimeoutExpired:
            return {
                "ok": False,
                "error": "OCR timed out (>60s). Try cropping closer or checking lighting.",
                "text": "",
                "lang_used": lang_used,
                "duration_ms": int((time.monotonic() - t0) * 1000),
            }

    elapsed_ms = int((time.monotonic() - t0) * 1000)
    if proc.returncode != 0:
        err = (proc.stderr or proc.stdout or "Unknown tesseract error").strip()
        return {
            "ok": False,
            "error": err,
            "text": "",
            "lang_used": lang_used,
            "duration_ms": elapsed_ms,
        }

    return {
        "ok": True,
        "text": cleaned,
        "lang_used": lang_used,
        "requested_lang": lang,
        "duration_ms": elapsed_ms,
    }


def extract_text_from_pdf(
    pdf_path: Path,
    ocr_lang: str = "eng+rus",
    max_ocr_pages: int = 15,
) -> tuple[str, str]:
    """
    Extract text from a PDF using pdftotext first.
    If the PDF is scanned/image-only (<40 chars/page), automatically falls back
    to pdftoppm + tesseract OCR page-by-page.
    Returns (text, method_used).
    """
    text = ""
    if shutil.which("pdftotext"):
        try:
            proc = subprocess.run(
                ["pdftotext", "-layout", str(pdf_path), "-"],
                capture_output=True,
                text=True,
                timeout=45,
                check=False,
            )
            if proc.returncode == 0:
                text = proc.stdout or ""
        except Exception:
            text = ""

    # Count pages heuristically via form-feeds
    pages = max(1, text.count("\f"))
    non_ws = len("".join(text.split()))
    if non_ws >= pages * 40:
        return _clean_ocr_text(text), "pdftotext"

    # Scanned PDF fallback: render PNGs at 150 DPI and OCR each page
    caps = get_ocr_capabilities()
    if not (caps["pdftoppm"] and caps["tesseract"]):
        return _clean_ocr_text(text), "pdftotext-empty"

    lang_used = resolve_tesseract_lang(ocr_lang, caps["languages"])
    extracted_pages: list[str] = []
    with tempfile.TemporaryDirectory(prefix="localai_pdf_") as tmpdir:
        prefix = Path(tmpdir) / "page"
        try:
            subprocess.run(
                [
                    "pdftoppm",
                    "-png",
                    "-r",
                    "150",
                    "-f",
                    "1",
                    "-l",
                    str(max_ocr_pages),
                    str(pdf_path),
                    str(prefix),
                ],
                capture_output=True,
                timeout=90,
                check=False,
            )
        except Exception:
            return _clean_ocr_text(text), "pdftoppm-failed"

        pngs = sorted(Path(tmpdir).glob("page-*.png"))
        for idx, png in enumerate(pngs, start=1):
            res = run_ocr_image_bytes(png.read_bytes(), lang=lang_used, psm=6, suffix=".png")
            if res.get("ok") and res.get("text"):
                extracted_pages.append(f"## Page {idx}\n{res['text']}")

    if extracted_pages:
        return "\n\n".join(extracted_pages), f"pdf-ocr({lang_used})"
    return _clean_ocr_text(text), "pdftotext-empty"


def _clean_ocr_text(raw: str) -> str:
    """Normalize whitespace and fix common Tesseract misreads in Steel Structures papers."""
    text = raw.replace("\r\n", "\n").replace("\r", "\n").replace("\f", "\n\n")
    # Common engineering OCR cleanups (conservative, never alters real numbers)
    replacements = [
        ("N/mm2", "N/mm²"),
        ("N/mm?", "N/mm²"),
        ("mm2", "mm²"),
        ("cm2", "cm²"),
        ("cm4", "cm⁴"),
        ("mm4", "mm⁴"),
        ("kN*m", "kN·m"),
        ("kN-m", "kN·m"),
        ("GB50017", "GB 50017"),
        ("Q2358", "Q235B"),
        ("Q3558", "Q355B"),
        ("Q3458", "Q345B"),
        ("<=", "≤"),
        (">=", "≥"),
    ]
    for bad, good in replacements:
        text = text.replace(bad, good)
    lines = [line.rstrip() for line in text.split("\n")]
    out: list[str] = []
    blank_run = 0
    for line in lines:
        if not line.strip():
            blank_run += 1
            if blank_run <= 1:
                out.append("")
        else:
            blank_run = 0
            out.append(line)
    return "\n".join(out).strip()
