"""Configuration, hardware/RAM detection, and model profiles for iPhone Swipterm."""

from __future__ import annotations

import os
from pathlib import Path
from typing import Any

BASE_DIR = Path(__file__).resolve().parent.parent
APP_DIR = BASE_DIR / "app"
STATIC_DIR = APP_DIR / "static"
KNOWLEDGE_DIR = BASE_DIR / "knowledge"
BUNDLED_KB_DIR = KNOWLEDGE_DIR / "steel_structures"
BUNDLED_PDF_DIR = KNOWLEDGE_DIR / "pdfs"
DATA_DIR = BASE_DIR / "data"
UPLOADS_DIR = DATA_DIR / "uploads"
DB_PATH = DATA_DIR / "index.db"
SETTINGS_PATH = DATA_DIR / "settings.json"
MODELS_DIR = BASE_DIR / "models"

WEB_HOST = os.environ.get("LOCALAI_HOST", "0.0.0.0")
WEB_PORT = int(os.environ.get("LOCALAI_PORT", "8080"))
LLM_HOST = os.environ.get("LLAMA_HOST", "127.0.0.1")
LLM_PORT = int(os.environ.get("LLAMA_PORT", "8081"))
LLM_BASE_URL = f"http://{LLM_HOST}:{LLM_PORT}"
LLM_MODE = os.environ.get("LOCALAI_MODE", "text")  # "text" or "vision"
LLM_PROFILE = os.environ.get("LOCALAI_PROFILE", "balanced")

# Standard Swipterm iPhone folder conventions
IPHONE_EXTRA_DIRS = [
    Path("/home/iphone/files/courses"),
    Path("/home/iphone/files/notes"),
    Path("/home/iphone/files/inbox"),
]

# Model profiles auto-tuned across iPhones (4 GB iPhone 13 -> 6 GB Pro -> 8 GB+ Pro/Laptop)
MODEL_PROFILES: dict[str, dict[str, Any]] = {
    "lite": {
        "name": "Qwen2.5-0.5B-Instruct (Q4_K_M)",
        "file": "qwen2.5-0.5b-instruct-q4_k_m.gguf",
        "ram_mb": 580,
        "ctx_size": 2048,
        "notes": "Ultra-safe (~0.58 GB RAM). For tight Swipterm VMs (<1.8 GB) or instant replies.",
    },
    "compact": {
        "name": "Qwen2.5-1.5B-Instruct (Q3_K_M)",
        "file": "qwen2.5-1.5b-instruct-q3_k_m.gguf",
        "ram_mb": 1050,
        "ctx_size": 2048,
        "notes": "Tuned for standard iPhone 13 (4 GB device RAM / ~2.0 GB Swipterm VM, A15 Bionic).",
    },
    "balanced": {
        "name": "Qwen2.5-1.5B-Instruct (Q4_K_M)",
        "file": "qwen2.5-1.5b-instruct-q4_k_m.gguf",
        "ram_mb": 1400,
        "ctx_size": 3072,
        "notes": "Tuned for 6 GB iPhones (iPhone 12 Pro / 13 Pro / 14, ~3.0 GB Swipterm VM).",
    },
    "pro": {
        "name": "Qwen2.5-3B-Instruct (Q4_K_M)",
        "file": "qwen2.5-3b-instruct-q4_k_m.gguf",
        "ram_mb": 2400,
        "ctx_size": 3072,
        "notes": "For stronger iPhones (8 GB+ RAM / >=4 GB VM) or laptops. Best math & RU.",
    },
    "vision": {
        "name": "SmolVLM-500M-Instruct (Q8_0 Vision)",
        "file": "SmolVLM-500M-Instruct-Q8_0.gguf",
        "mmproj": "mmproj-SmolVLM-500M-Instruct-Q8_0.gguf",
        "ram_mb": 900,
        "ctx_size": 2048,
        "notes": "Direct image/diagram/handwriting understanding (~0.9 GB RAM).",
    },
}

SUPPORTED_TEXT_EXTS = {".md", ".txt", ".csv", ".json", ".log", ".py", ".tex"}
SUPPORTED_PDF_EXTS = {".pdf"}
SUPPORTED_IMAGE_EXTS = {".png", ".jpg", ".jpeg", ".webp", ".bmp", ".tif", ".tiff"}
ALL_SUPPORTED_EXTS = SUPPORTED_TEXT_EXTS | SUPPORTED_PDF_EXTS | SUPPORTED_IMAGE_EXTS


def ensure_dirs() -> None:
    """Create runtime data directories safely."""
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    UPLOADS_DIR.mkdir(parents=True, exist_ok=True)
    MODELS_DIR.mkdir(parents=True, exist_ok=True)


def get_memory_info() -> dict[str, Any]:
    """Read Linux /proc/meminfo without external dependencies."""
    info: dict[str, int] = {}
    meminfo = Path("/proc/meminfo")
    if meminfo.exists():
        try:
            for line in meminfo.read_text(encoding="utf-8", errors="ignore").splitlines():
                if ":" not in line:
                    continue
                key, rest = line.split(":", 1)
                parts = rest.strip().split()
                if parts and parts[0].isdigit():
                    info[key] = int(parts[0])  # kB
        except OSError:
            pass
    total_mb = round(info.get("MemTotal", 0) / 1024)
    avail_mb = round(info.get("MemAvailable", info.get("MemFree", 0)) / 1024)
    swap_mb = round(info.get("SwapTotal", 0) / 1024)

    if total_mb and total_mb < 1800:
        recommended = "lite"
    elif total_mb and total_mb < 2600:
        recommended = "compact"
    elif total_mb and total_mb < 3800:
        recommended = "balanced"
    else:
        recommended = "pro"

    return {
        "total_mb": total_mb,
        "available_mb": avail_mb,
        "swap_mb": swap_mb,
        "cpu_cores": os.cpu_count() or 1,
        "recommended_profile": recommended,
        "is_swipterm": Path("/home/iphone").exists() or "swipterm" in os.uname().release.lower(),
        "arch": os.uname().machine,
    }
