# SteelAI Offline — Local AI + OCR + RAG for iPhone (Swipterm)

A **100% offline** AI study assistant, OCR scanner, Russian ↔ English translator, and local RAG knowledge base designed specifically for **iPhone 12 Pro** (and newer iPhones) running **Swipterm** (Fedora 45 ARM64, 3.0 GiB VM RAM, 0 swap, Python 3.15) and used from **iPhone Safari** (`http://localhost:8080`).

Pre-loaded with your **Steel Structures Design (GB 50017-2017)** course pack — aligned with *Basic Principles of Steel Structures Design* (Zhao Bida, Ruan Weidong, Cheng Xin, Metallurgical Industry Press):
- All Chapter 1–7 Thinking Questions & Exam Reference Sheets
- All 15 Worked Examples (**Examples 5-1 to 8-3**), accurately transcribed from the scanned PDF
- Complete **GB 50017-2017 Formula Sheet & Lookup Tables** (Q235/Q355 strengths, welds, ordinary & high-strength bolts, `φ` buckling curves, beam LTB `φb`, stiffener rules, beam-columns)
- **English ↔ Russian Steel Structures Engineering Glossary** (90+ terms)

---

## Built for Normal iPhone 13 (4 GB RAM, A15 Bionic) — Zero Configuration

No model picking needed — `./setup.sh && ./start.sh` uses one universal, iPhone 13–safe setup that also runs great on newer iPhones:

- **Default Model:** `Qwen2.5-1.5B-Instruct` (`Q4_K_M`, ~1.04 GB download, **~1.25 GB peak RAM**, `ctx=2048`, `q8_0` KV cache, `-j1` RAM-safe C++ compile so Swipterm never OOMs).
- **Automatic Safety Fallback:** If a VM has `< 1.5 GB` RAM, `setup.sh` automatically selects `Qwen2.5-0.5B-Instruct` (`Q4_K_M`, ~600 MB RAM).
- **Full A4 Page OCR:** Captures up to **2400px** (~210 DPI on A4) with adaptive shadow-removal normalization (**Auto A4 Doc**) + Tesseract `--psm 3` automatic full-page layout reading + multi-question RAG splitting so an entire A4 exam/problem sheet is read and answered question-by-question in English, Russian, or Bilingual EN+RU.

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
