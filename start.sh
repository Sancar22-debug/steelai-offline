#!/usr/bin/env bash
set -euo pipefail

# SteelAI Offline — Launch local llama-server + Safari Web UI
# Usage:
#   ./start.sh                    # Auto-selects installed model (compact/lite/balanced/pro)
#   ./start.sh --profile lite     # Force Qwen2.5-0.5B Q4_K_M (~0.58 GB RAM)
#   ./start.sh --profile compact  # Force Qwen2.5-1.5B Q3_K_M (~1.05 GB RAM, iPhone 13 4 GB)
#   ./start.sh --profile balanced # Force Qwen2.5-1.5B Q4_K_M (~1.40 GB RAM, 6 GB iPhone)
#   ./start.sh --profile pro      # Force Qwen2.5-3B Q4_K_M (>=4 GB VM RAM)
#   ./start.sh --vision           # Launch SmolVLM-500M Vision mode (diagrams/handwriting)
#   ./start.sh --rag-only         # Launch Web UI + OCR + Instant Search without LLM
#   ./start.sh --port 8080        # Custom Safari port

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$ROOT_DIR"

PROFILE=""
VISION_MODE=0
RAG_ONLY=0
WEB_PORT="${LOCALAI_PORT:-8080}"
LLM_PORT="${LLAMA_PORT:-8081}"

while [[ $# -gt 0 ]]; do
  case "$1" in
    --profile)
      PROFILE="${2:-balanced}"
      shift 2
      ;;
    --vision)
      VISION_MODE=1
      shift
      ;;
    --rag-only)
      RAG_ONLY=1
      shift
      ;;
    --port)
      WEB_PORT="${2:-8080}"
      shift 2
      ;;
    -h|--help)
      sed -n '3,10p' "$0"
      exit 0
      ;;
    *)
      echo "Unknown option: $1"
      exit 1
      ;;
  esac
done

mkdir -p "$ROOT_DIR/data"

LLAMA_BIN="$ROOT_DIR/bin/llama-server"
if [[ ! -x "$LLAMA_BIN" ]]; then
  LLAMA_BIN="$(command -v llama-server || true)"
fi

MEM_TOTAL_KB=$(awk '/MemTotal/ {print $2}' /proc/meminfo 2>/dev/null || echo 3072000)
MEM_TOTAL_MB=$((MEM_TOTAL_KB / 1024))
CPU_CORES=$(nproc 2>/dev/null || echo 4)
# Leave 1–2 cores free so iPhone Safari + OS stay snappy
THREADS=$((CPU_CORES > 4 ? 4 : CPU_CORES))
[[ "$THREADS" -lt 2 ]] && THREADS=2

# Auto-pick downloaded model safely based on available VM RAM
if [[ "$VISION_MODE" -eq 0 && -z "$PROFILE" ]]; then
  if [[ "$MEM_TOTAL_MB" -lt 2600 ]]; then
    if [[ -f "$ROOT_DIR/models/qwen2.5-1.5b-instruct-q3_k_m.gguf" ]]; then
      PROFILE="compact"
    elif [[ -f "$ROOT_DIR/models/qwen2.5-0.5b-instruct-q4_k_m.gguf" ]]; then
      PROFILE="lite"
    elif [[ -f "$ROOT_DIR/models/qwen2.5-1.5b-instruct-q4_k_m.gguf" ]]; then
      PROFILE="balanced"
    else
      PROFILE="compact"
    fi
  else
    if [[ -f "$ROOT_DIR/models/qwen2.5-1.5b-instruct-q4_k_m.gguf" ]]; then
      PROFILE="balanced"
    elif [[ -f "$ROOT_DIR/models/qwen2.5-1.5b-instruct-q3_k_m.gguf" ]]; then
      PROFILE="compact"
    elif [[ -f "$ROOT_DIR/models/qwen2.5-0.5b-instruct-q4_k_m.gguf" ]]; then
      PROFILE="lite"
    elif [[ -f "$ROOT_DIR/models/qwen2.5-3b-instruct-q4_k_m.gguf" ]]; then
      PROFILE="pro"
    else
      PROFILE="balanced"
    fi
  fi
fi

LLAMA_PID=""
cleanup() {
  echo ""
  echo "[start.sh] Stopping services..."
  if [[ -n "$LLAMA_PID" ]] && kill -0 "$LLAMA_PID" 2>/dev/null; then
    kill "$LLAMA_PID" 2>/dev/null || true
    wait "$LLAMA_PID" 2>/dev/null || true
  fi
  rm -f "$ROOT_DIR/data/llama.pid" "$ROOT_DIR/data/web.pid"
}
trap cleanup EXIT INT TERM

if [[ "$RAG_ONLY" -eq 0 ]]; then
  if [[ -z "$LLAMA_BIN" || ! -x "$LLAMA_BIN" ]]; then
    echo "[!] llama-server not found. Starting in RAG + OCR only mode (run ./setup.sh to build llama-server)."
    RAG_ONLY=1
  fi
fi

export LOCALAI_MODE="text"
export LOCALAI_PROFILE="${PROFILE:-vision}"

if [[ "$RAG_ONLY" -eq 0 ]]; then
  MODEL_PATH=""
  MMPROJ_ARGS=()
  CTX_SIZE=3072
  BATCH_SIZE=256
  UBATCH_SIZE=128

  if [[ "$MEM_TOTAL_MB" -lt 2600 ]]; then
    CTX_SIZE=2048
    BATCH_SIZE=128
    UBATCH_SIZE=64
  fi

  if [[ "$VISION_MODE" -eq 1 ]]; then
    export LOCALAI_MODE="vision"
    export LOCALAI_PROFILE="vision"
    MODEL_PATH="$ROOT_DIR/models/SmolVLM-500M-Instruct-Q8_0.gguf"
    MMPROJ_PATH="$ROOT_DIR/models/mmproj-SmolVLM-500M-Instruct-Q8_0.gguf"
    CTX_SIZE=2048
    if [[ ! -f "$MODEL_PATH" || ! -f "$MMPROJ_PATH" ]]; then
      echo "[ERROR] Vision model files missing. Run: ./setup.sh --vision"
      exit 1
    fi
    MMPROJ_ARGS=(--mmproj "$MMPROJ_PATH")
  else
    case "$PROFILE" in
      lite)
        MODEL_PATH="$ROOT_DIR/models/qwen2.5-0.5b-instruct-q4_k_m.gguf"
        CTX_SIZE=2048
        ;;
      compact)
        MODEL_PATH="$ROOT_DIR/models/qwen2.5-1.5b-instruct-q3_k_m.gguf"
        CTX_SIZE=2048
        ;;
      balanced)
        MODEL_PATH="$ROOT_DIR/models/qwen2.5-1.5b-instruct-q4_k_m.gguf"
        ;;
      pro)
        MODEL_PATH="$ROOT_DIR/models/qwen2.5-3b-instruct-q4_k_m.gguf"
        if [[ "$MEM_TOTAL_MB" -lt 3800 ]]; then
          echo "[!] WARNING: Running 3B model on ${MEM_TOTAL_MB} MB VM RAM — reducing ctx-size to 2048 for safety."
          CTX_SIZE=2048
        fi
        ;;
      *)
        echo "[ERROR] Unknown profile: $PROFILE"
        exit 1
        ;;
    esac

    if [[ ! -f "$MODEL_PATH" ]]; then
      echo "[!] Model not found at $MODEL_PATH."
      echo "    Run: ./setup.sh --profile ${PROFILE}"
      echo "    Starting in RAG + OCR only mode for now..."
      RAG_ONLY=1
    fi
  fi

  export LOCALAI_CTX_SIZE="$CTX_SIZE"

  if [[ "$RAG_ONLY" -eq 0 ]]; then
    echo "[start.sh] Launching llama-server (${LOCALAI_PROFILE}, ctx=${CTX_SIZE}, threads=${THREADS})..."
    # Memory-safe flags for 0-swap Swipterm VMs: quantized KV cache (q8_0), parallel=1, no mlock
    "$LLAMA_BIN" \
      --model "$MODEL_PATH" \
      "${MMPROJ_ARGS[@]}" \
      --host 127.0.0.1 \
      --port "$LLM_PORT" \
      --ctx-size "$CTX_SIZE" \
      --batch-size "$BATCH_SIZE" \
      --ubatch-size "$UBATCH_SIZE" \
      --threads "$THREADS" \
      --cache-type-k q8_0 \
      --cache-type-v q8_0 \
      --parallel 1 \
      --no-warmup \
      > "$ROOT_DIR/data/llama-server.log" 2>&1 &

    LLAMA_PID=$!
    echo "$LLAMA_PID" > "$ROOT_DIR/data/llama.pid"

    echo -n "[start.sh] Waiting for local LLM to load"
    for _ in $(seq 1 60); do
      if ! kill -0 "$LLAMA_PID" 2>/dev/null; then
        echo ""
        echo "[ERROR] llama-server exited unexpectedly. Last log lines:"
        tail -n 20 "$ROOT_DIR/data/llama-server.log" || true
        exit 1
      fi
      if curl --noproxy '*' -fsS "http://127.0.0.1:${LLM_PORT}/health" >/dev/null 2>&1; then
        echo " READY!"
        break
      fi
      echo -n "."
      sleep 1
    done
  fi
fi

echo ""
echo "============================================================"
echo "  SteelAI Offline is RUNNING!"
echo "  Open in iPhone Safari:  http://localhost:${WEB_PORT}"
echo "  Mode: ${LOCALAI_MODE} (${LOCALAI_PROFILE}) | Press Ctrl+C to stop"
echo "============================================================"
echo ""

export LOCALAI_PORT="$WEB_PORT"
export LLAMA_PORT="$LLM_PORT"
echo "$$" > "$ROOT_DIR/data/web.pid"
python3 -m app.server
