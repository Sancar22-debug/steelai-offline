#!/usr/bin/env bash
set -euo pipefail

# SteelAI Offline — One-Command Setup for iPhone Swipterm (iPhone 13 4 GB -> 6 GB/8 GB Pro)
# Usage:
#   ./setup.sh                      # Auto-detects VM RAM (iPhone 13 -> compact/lite, 6 GB Pro -> balanced)
#   ./setup.sh --profile lite       # Ultra-safe Qwen2.5-0.5B Q4_K_M (~400 MB, <1.8 GB VM)
#   ./setup.sh --profile compact    # iPhone 13 (4 GB RAM) Qwen2.5-1.5B Q3_K_M (~840 MB, ~1.05 GB RAM)
#   ./setup.sh --profile balanced   # 6 GB iPhone (12/13 Pro) Qwen2.5-1.5B Q4_K_M (~1.05 GB, ~1.4 GB RAM)
#   ./setup.sh --profile pro        # 8 GB+ iPhone / Laptop Qwen2.5-3B Q4_K_M (~1.95 GB)
#   ./setup.sh --vision             # Also download SmolVLM-500M for diagrams/handwriting
#   HF_ENDPOINT=https://hf-mirror.com ./setup.sh   # Optional Hugging Face mirror

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$ROOT_DIR"

PROFILE="auto"
WITH_VISION=0
SKIP_DEPS=0
SKIP_BUILD=0
SKIP_MODEL=0
HF_BASE="${HF_ENDPOINT:-https://huggingface.co}"

while [[ $# -gt 0 ]]; do
  case "$1" in
    --profile)
      PROFILE="${2:-balanced}"
      shift 2
      ;;
    --vision)
      WITH_VISION=1
      shift
      ;;
    --skip-deps)
      SKIP_DEPS=1
      shift
      ;;
    --skip-build)
      SKIP_BUILD=1
      shift
      ;;
    --skip-model)
      SKIP_MODEL=1
      shift
      ;;
    -h|--help)
      sed -n '3,11p' "$0"
      exit 0
      ;;
    *)
      echo "Unknown option: $1"
      exit 1
      ;;
  esac
done

MEM_TOTAL_KB=$(awk '/MemTotal/ {print $2}' /proc/meminfo 2>/dev/null || echo 2048000)
MEM_TOTAL_MB=$((MEM_TOTAL_KB / 1024))
CPU_CORES=$(nproc 2>/dev/null || echo 4)

if [[ "$PROFILE" == "auto" ]]; then
  if [[ "$MEM_TOTAL_MB" -lt 1800 ]]; then
    PROFILE="lite"
  elif [[ "$MEM_TOTAL_MB" -lt 2600 ]]; then
    PROFILE="compact"
  elif [[ "$MEM_TOTAL_MB" -lt 3800 ]]; then
    PROFILE="balanced"
  else
    PROFILE="pro"
  fi
fi

echo "============================================================"
echo "  SteelAI Offline Setup (iPhone Swipterm / Linux)"
echo "  Arch: $(uname -m) | Cores: ${CPU_CORES} | RAM: ${MEM_TOTAL_MB} MB"
echo "  Selected profile: ${PROFILE} | Vision: ${WITH_VISION}"
echo "============================================================"

if [[ "$PROFILE" == "pro" && "$MEM_TOTAL_MB" -lt 3800 ]]; then
  echo "[!] WARNING: Your VM has ${MEM_TOTAL_MB} MB RAM (<3.8 GB)."
  echo "    Qwen2.5-3B ('pro') may OOM on a 0-swap Swipterm VM."
elif [[ "$PROFILE" == "balanced" && "$MEM_TOTAL_MB" -lt 2500 ]]; then
  echo "[!] WARNING: Your VM has ${MEM_TOTAL_MB} MB RAM (typical 4 GB iPhone 13)."
  echo "    Recommended for 4 GB iPhone 13: --profile compact (Q3_K_M) or --profile lite (0.5B)."
fi

# 1. Install native OS dependencies (zero fragile pip binary wheels!)
if [[ "$SKIP_DEPS" -eq 0 ]]; then
  echo ""
  echo "[1/4] Installing native OCR, PDF, and C++ build tools..."
  if command -v dnf >/dev/null 2>&1; then
    SUDO=""
    [[ $EUID -ne 0 ]] && command -v sudo >/dev/null 2>&1 && SUDO="sudo"
    $SUDO dnf install -y \
      tesseract \
      tesseract-langpack-eng \
      tesseract-langpack-rus \
      poppler-utils \
      cmake \
      gcc-c++ \
      make \
      git \
      curl
  elif command -v apt-get >/dev/null 2>&1; then
    SUDO=""
    [[ $EUID -ne 0 ]] && command -v sudo >/dev/null 2>&1 && SUDO="sudo"
    $SUDO apt-get update
    $SUDO apt-get install -y \
      tesseract-ocr \
      tesseract-ocr-eng \
      tesseract-ocr-rus \
      poppler-utils \
      cmake \
      g++ \
      make \
      git \
      curl
  elif command -v pacman >/dev/null 2>&1; then
    SUDO=""
    [[ $EUID -ne 0 ]] && command -v sudo >/dev/null 2>&1 && SUDO="sudo"
    $SUDO pacman -Sy --needed --noconfirm \
      tesseract \
      tesseract-data-eng \
      tesseract-data-rus \
      poppler \
      cmake \
      gcc \
      make \
      git \
      curl
  else
    echo "[!] Unsupported package manager. Please install: tesseract (+eng/rus), poppler-utils, cmake, g++, git, curl."
  fi
fi

# 2. Build llama-server from llama.cpp with RAM-safe job count
mkdir -p "$ROOT_DIR/bin" "$ROOT_DIR/models" "$ROOT_DIR/data/uploads"

if [[ "$SKIP_BUILD" -eq 0 ]]; then
  echo ""
  echo "[2/4] Building llama-server from llama.cpp..."
  if [[ ! -d "$ROOT_DIR/llama.cpp/.git" ]]; then
    git clone --depth 1 https://github.com/ggml-org/llama.cpp.git "$ROOT_DIR/llama.cpp"
  else
    echo "    llama.cpp directory already exists; keeping current checkout."
  fi

  # Critical for 0-swap iPhone Swipterm VMs: -j1 on 4 GB iPhone 13 (<2.6 GB VM), -j2 on 6 GB iPhone
  if [[ "$MEM_TOTAL_MB" -lt 2600 ]]; then
    BUILD_JOBS=1
  elif [[ "$MEM_TOTAL_MB" -lt 4500 ]]; then
    BUILD_JOBS=2
  else
    BUILD_JOBS=$((CPU_CORES > 4 ? 4 : CPU_CORES))
  fi
  echo "    Compiling llama-server with -j${BUILD_JOBS} (RAM-safe mode)..."

  cmake -S "$ROOT_DIR/llama.cpp" -B "$ROOT_DIR/llama.cpp/build" \
    -DCMAKE_BUILD_TYPE=Release \
    -DGGML_NATIVE=ON \
    -DLLAMA_CURL=OFF \
    -DLLAMA_BUILD_TESTS=OFF \
    -DLLAMA_BUILD_EXAMPLES=OFF \
    -DLLAMA_BUILD_SERVER=ON

  cmake --build "$ROOT_DIR/llama.cpp/build" --target llama-server -j"$BUILD_JOBS"

  if [[ -x "$ROOT_DIR/llama.cpp/build/bin/llama-server" ]]; then
    cp -f "$ROOT_DIR/llama.cpp/build/bin/llama-server" "$ROOT_DIR/bin/llama-server"
  elif [[ -x "$ROOT_DIR/llama.cpp/build/llama-server" ]]; then
    cp -f "$ROOT_DIR/llama.cpp/build/llama-server" "$ROOT_DIR/bin/llama-server"
  else
    echo "[ERROR] llama-server binary not found after build!"
    exit 1
  fi
  chmod +x "$ROOT_DIR/bin/llama-server"
  echo "    Installed: $ROOT_DIR/bin/llama-server"
fi

# 3. Download GGUF model(s) once (resumable)
download_file() {
  local url="$1"
  local dest="$2"
  echo "    Downloading: $(basename "$dest")"
  echo "    From: $url"
  curl -fL -C - --retry 3 --progress-bar -o "$dest" "$url"
}

if [[ "$SKIP_MODEL" -eq 0 ]]; then
  echo ""
  echo "[3/4] Downloading offline GGUF model (profile: ${PROFILE})..."
  case "$PROFILE" in
    lite)
      download_file \
        "${HF_BASE}/Qwen/Qwen2.5-0.5B-Instruct-GGUF/resolve/main/qwen2.5-0.5b-instruct-q4_k_m.gguf" \
        "$ROOT_DIR/models/qwen2.5-0.5b-instruct-q4_k_m.gguf"
      ;;
    compact)
      download_file \
        "${HF_BASE}/Qwen/Qwen2.5-1.5B-Instruct-GGUF/resolve/main/qwen2.5-1.5b-instruct-q3_k_m.gguf" \
        "$ROOT_DIR/models/qwen2.5-1.5b-instruct-q3_k_m.gguf"
      ;;
    balanced)
      download_file \
        "${HF_BASE}/Qwen/Qwen2.5-1.5B-Instruct-GGUF/resolve/main/qwen2.5-1.5b-instruct-q4_k_m.gguf" \
        "$ROOT_DIR/models/qwen2.5-1.5b-instruct-q4_k_m.gguf"
      ;;
    pro)
      download_file \
        "${HF_BASE}/Qwen/Qwen2.5-3B-Instruct-GGUF/resolve/main/qwen2.5-3b-instruct-q4_k_m.gguf" \
        "$ROOT_DIR/models/qwen2.5-3b-instruct-q4_k_m.gguf"
      ;;
    *)
      echo "[ERROR] Invalid profile: $PROFILE (use auto, lite, compact, balanced, or pro)"
      exit 1
      ;;
  esac

  if [[ "$WITH_VISION" -eq 1 ]]; then
    echo "    Downloading optional Vision model (SmolVLM-500M-Instruct Q8_0)..."
    download_file \
      "${HF_BASE}/ggml-org/SmolVLM-500M-Instruct-GGUF/resolve/main/SmolVLM-500M-Instruct-Q8_0.gguf" \
      "$ROOT_DIR/models/SmolVLM-500M-Instruct-Q8_0.gguf"
    download_file \
      "${HF_BASE}/ggml-org/SmolVLM-500M-Instruct-GGUF/resolve/main/mmproj-SmolVLM-500M-Instruct-Q8_0.gguf" \
      "$ROOT_DIR/models/mmproj-SmolVLM-500M-Instruct-Q8_0.gguf"
  fi
fi

# 4. Pre-build local SQLite FTS5 RAG index
echo ""
echo "[4/4] Building offline Steel Structures RAG index (EN + RU)..."
python3 -c '
from app.rag import LocalRAG
rag = LocalRAG()
stats = rag.reindex_all(force=False)
print(f"    Indexed {stats[\"documents\"]} documents ({stats[\"chunks\"]} chunks) in {stats[\"duration_ms\"]} ms")
'

echo ""
echo "============================================================"
echo "  Setup complete! Start your offline AI with:"
echo "    ./start.sh"
if [[ "$WITH_VISION" -eq 1 ]]; then
  echo "  Or start in Vision mode (diagrams/handwriting):"
  echo "    ./start.sh --vision"
fi
echo "  Then open iPhone Safari -> http://localhost:8080"
echo "============================================================"
