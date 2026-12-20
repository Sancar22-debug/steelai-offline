# SteelAI Offline — Local AI + OCR + RAG for iPhone (Swipterm)

A **100% offline** AI study assistant, OCR scanner, Russian ↔ English translator, and local RAG knowledge base designed specifically for **iPhone 12 Pro** (and newer iPhones) running **Swipterm** (Fedora 45 ARM64, 3.0 GiB VM RAM, 0 swap, Python 3.15) and used from **iPhone Safari** (`http://localhost:8080`).

Pre-loaded with your **Steel Structures Design (GB 50017-2017)** course pack — aligned with *Basic Principles of Steel Structures Design* (Zhao Bida, Ruan Weidong, Cheng Xin, Metallurgical Industry Press):
- All Chapter 1–7 Thinking Questions & Exam Reference Sheets
- All 15 Worked Examples (**Examples 5-1 to 8-3**), accurately transcribed from the scanned PDF
- Complete **GB 50017-2017 Formula Sheet & Lookup Tables** (Q235/Q355 strengths, welds, ordinary & high-strength bolts, `φ` buckling curves, beam LTB `φb`, stiffener rules, beam-columns)
- **English ↔ Russian Steel Structures Engineering Glossary** (90+ terms)

---

## Hardware Auto-Sizing (iPhone 13 4 GB → 6 GB/8 GB Pro)

`./setup.sh` **automatically reads your Swipterm VM RAM** and chooses the safest compile jobs (`-j1` on 4 GB iPhone 13, `-j2` on 6 GB iPhones) and model size so it never OOMs:

| Target Device | Swipterm VM RAM | Auto Profile | Local Model | Peak RAM |
| :--- | :--- | :--- | :--- | :--- |
| **iPhone 13 (standard, A15, 4 GB RAM)** | **~1.8–2.5 GiB (0 swap)** | **`compact`** | `Qwen2.5-1.5B-Instruct` (`Q3_K_M`, ~840 MB) | **~1.05 GB** |
| Tight VM / iPhone 13 if VM < 1.8 GB | `< 1.8 GiB` | **`lite`** | `Qwen2.5-0.5B-Instruct` (`Q4_K_M`, ~400 MB) | **~0.58 GB** |
| **iPhone 12 Pro / 13 Pro / 14 (6 GB RAM)** | **~2.6–3.7 GiB (0 swap)** | **`balanced`** | `Qwen2.5-1.5B-Instruct` (`Q4_K_M`, ~1.05 GB) | **~1.40 GB** |
| **Stronger iPhone (8 GB+ RAM) / Laptop** | `≥ 3.8 GiB` | **`pro`** | `Qwen2.5-3B-Instruct` (`Q4_K_M`, ~1.95 GB) | **~2.40 GB** |
| Diagram / Handwriting Mode | `≥ 2.0 GiB` | `--vision` | `SmolVLM-500M-Instruct` (`Q8_0` + mmproj) | **~0.90 GB** |

> **Why zero pip wheels?** Swipterm runs **Python 3.15**, where compiled wheels (`llama-cpp-python`, `onnxruntime`, `numpy`) frequently break. This project uses **100% Python standard library** + native `dnf` packages (`tesseract`, `poppler-utils`) + locally compiled `llama-server` (`-j2` RAM-safe build).

---

## One-Command Deploy on iPhone (Swipterm)

Open **Swipterm** on your iPhone and run:

```bash
git clone https://github.com/Sancar22-debug/steelai-offline.git localAI
cd localAI
./setup.sh
./start.sh
```

Then open **iPhone Safari** and go to:

```text
http://localhost:8080
```

> **Tip for China / slow Hugging Face connections:** Use a mirror during setup:
> ```bash
> HF_ENDPOINT=https://hf-mirror.com ./setup.sh
> ```

### Optional Modes

```bash
# Ultra-lightweight (fastest on tight RAM)
./setup.sh --profile lite && ./start.sh --profile lite

# Stronger iPhone (>=4 GB VM RAM) or laptop
./setup.sh --profile pro && ./start.sh --profile pro

# Direct image/diagram Vision mode (SmolVLM-500M)
./setup.sh --vision && ./start.sh --vision

# Instant OCR + Search only (zero LLM RAM)
./start.sh --rag-only

# Stop all services
./stop.sh
```

---

## Инструкция на русском (для друга на iPhone Swipterm)

1. Откройте **Swipterm** на iPhone и выполните:
   ```bash
   git clone https://github.com/Sancar22-debug/steelai-offline.git localAI
   cd localAI
   ./setup.sh
   ./start.sh
   ```
2. Откройте **Safari** на iPhone и перейдите по адресу: **`http://localhost:8080`**.
3. В правом верхнем углу нажмите **`🇷🇺 RU`** — интерфейс переключится на русский.
4. Выберите язык ответов ИИ: **`Русский`** или **`EN + RU`** (английское решение + понятное объяснение на русском).
5. Нажмите **«📷 Сделать фото»**, обрежьте задачу, нажмите **«🔍 Распознать текст (OCR)»** и **«Спросить»** — ИИ решит задачу по нормам **GB 50017** с опорой на конспекты и примеры **5-1…8-3**.
6. Возле каждого распознанного текста и ответа ИИ есть кнопки **`→ RU`** / **`→ EN`** для мгновенного офлайн-перевода с правильной строительной терминологией.

---

## Key Features

- **Mobile-First Safari UI (EN / RU):** Take photos directly with the iPhone camera (`capture="environment"`), rotate, crop margins, boost contrast / B&W document filter on HTML5 `<canvas>`, and run offline OCR (`eng+rus`).
- **Russian ↔ English Support Everywhere:** Bilingual UI, bilingual OCR (`tesseract-langpack-eng` + `tesseract-langpack-rus`), Russian-to-English RAG query expansion (search in Russian and still retrieve English GB 50017 notes!), and one-tap offline engineering translation.
- **Local RAG (`SQLite FTS5 + BM25`):** Upload `.pdf` (automatic `pdftotext` + scanned-PDF `pdftoppm` + Tesseract OCR fallback!), `.txt`, `.md`, `.csv`, `.json`, or photo notes, plus auto-index `/home/iphone/files/{courses,notes,inbox}`.
- **Instant Study Search (<10 ms):** Search worked examples, formulas, and glossary immediately even while the LLM is idle or offline.

---

## Project Structure

```text
localAI/
├── setup.sh                              # Installs dnf deps, builds llama-server (-j2), downloads GGUF
├── start.sh                              # RAM-aware launcher for llama-server + Python web app
├── stop.sh                               # Clean stop script
├── app/
│   ├── config.py                         # Memory detection, paths & model profiles
│   ├── ocr.py                            # Native Tesseract OCR + scanned-PDF fallback
│   ├── rag.py                            # SQLite FTS5 + BM25 + RU->EN engineering query expansion
│   ├── llm.py                            # Streaming llama-server client (text, translate, vision)
│   ├── server.py                         # Zero-dependency ThreadingHTTPServer (Python 3.10–3.15+)
│   └── static/                           # Offline mobile Safari SPA (index.html, styles.css, app.js)
├── knowledge/
│   ├── steel_structures/                 # Pre-indexed GB 50017 notes, Examples 5-1..8-3, tables, RU glossary
│   └── pdfs/                             # Original course PDFs (accessible in Safari)
└── tests/
    └── test_localai.py                   # Automated test suite
```
