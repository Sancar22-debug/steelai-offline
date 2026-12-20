"""Zero-dependency Python ThreadingHTTPServer for iPhone Safari Offline AI + OCR + RAG."""

from __future__ import annotations

import base64
import json
import mimetypes
import re
import sys
import urllib.parse
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any

from . import config
from .llm import (
    build_messages,
    check_llm_health,
    format_offline_rag_fallback,
    stream_chat_completion,
)
from .ocr import get_ocr_capabilities, run_ocr_image_bytes
from .rag import LocalRAG

MAX_JSON_BODY = 25 * 1024 * 1024  # 25 MB max payload (for uploaded PDFs / photos)

rag_engine = LocalRAG()


def _sanitize_filename(name: str) -> str:
    base = Path(name).name.strip()
    base = re.sub(r"[^0-9A-Za-zА-Яа-яЁё._ -]+", "_", base)
    return base[:120] or "upload.txt"


def _decode_b64_payload(b64_str: str) -> tuple[bytes, str]:
    """Decode raw base64 or data-URI string, returning (bytes, guessed_ext)."""
    ext = ".png"
    raw = b64_str.strip()
    if raw.startswith("data:") and "," in raw:
        header, raw = raw.split(",", 1)
        if "jpeg" in header or "jpg" in header:
            ext = ".jpg"
        elif "webp" in header:
            ext = ".webp"
        elif "pdf" in header:
            ext = ".pdf"
    return base64.b64decode(raw), ext


class LocalAIHandler(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def log_message(self, format: str, *args: Any) -> None:
        sys.stderr.write(f"[web] {self.address_string()} - {format % args}\n")

    def _send_json(self, payload: dict[str, Any], status: int = 200) -> None:
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def _send_sse_event(self, event: str, data: dict[str, Any]) -> None:
        chunk = f"event: {event}\ndata: {json.dumps(data, ensure_ascii=False)}\n\n".encode("utf-8")
        self.wfile.write(chunk)
        self.wfile.flush()

    def _read_json(self) -> dict[str, Any]:
        length = int(self.headers.get("Content-Length", "0") or "0")
        if length <= 0:
            return {}
        if length > MAX_JSON_BODY:
            raise ValueError("Request body too large (max 25 MB).")
        raw = self.rfile.read(length)
        return json.loads(raw.decode("utf-8"))

    def do_GET(self) -> None:
        parsed = urllib.parse.urlparse(self.path)
        path = parsed.path
        qs = urllib.parse.parse_qs(parsed.query)

        if path == "/" or path == "/index.html":
            self._serve_file(config.STATIC_DIR / "index.html")
            return
        if path.startswith("/static/"):
            rel = path[len("/static/"):]
            target = (config.STATIC_DIR / rel).resolve()
            if config.STATIC_DIR.resolve() in target.parents and target.is_file():
                self._serve_file(target)
                return
            self.send_error(HTTPStatus.NOT_FOUND)
            return

        if path.startswith("/api/pdfs/"):
            fname = urllib.parse.unquote(path[len("/api/pdfs/"):])
            target = (config.BUNDLED_PDF_DIR / Path(fname).name).resolve()
            if config.BUNDLED_PDF_DIR.resolve() in target.parents and target.is_file():
                self._serve_file(target)
                return
            self.send_error(HTTPStatus.NOT_FOUND)
            return

        if path == "/api/status":
            pdfs = []
            if config.BUNDLED_PDF_DIR.exists():
                pdfs = [
                    {"name": p.name, "size_bytes": p.stat().st_size, "url": f"/api/pdfs/{urllib.parse.quote(p.name)}"}
                    for p in sorted(config.BUNDLED_PDF_DIR.glob("*.pdf"))
                ]
            self._send_json(
                {
                    "ok": True,
                    "memory": config.get_memory_info(),
                    "llm": check_llm_health(),
                    "ocr": get_ocr_capabilities(),
                    "rag": rag_engine.get_stats(),
                    "profiles": config.MODEL_PROFILES,
                    "bundled_pdfs": pdfs,
                }
            )
            return

        if path == "/api/knowledge":
            self._send_json(
                {
                    "ok": True,
                    "stats": rag_engine.get_stats(),
                    "documents": rag_engine.list_documents(),
                }
            )
            return

        if path == "/api/knowledge/search":
            q = (qs.get("q") or [""])[0]
            try:
                limit = max(1, min(20, int((qs.get("limit") or ["8"])[0])))
            except ValueError:
                limit = 8
            hits = rag_engine.search(q, limit=limit)
            self._send_json({"ok": True, "query": q, "results": hits})
            return

        self.send_error(HTTPStatus.NOT_FOUND)

    def do_POST(self) -> None:
        parsed = urllib.parse.urlparse(self.path)
        path = parsed.path

        try:
            body = self._read_json()
        except ValueError as exc:
            self._send_json({"ok": False, "error": str(exc)}, status=413)
            return
        except Exception as exc:
            self._send_json({"ok": False, "error": f"Invalid JSON: {exc}"}, status=400)
            return

        if path == "/api/ocr":
            self._handle_ocr(body)
            return
        if path == "/api/ask":
            self._handle_ask_stream(body)
            return
        if path == "/api/translate":
            self._handle_translate_stream(body)
            return
        if path == "/api/knowledge/upload":
            self._handle_upload(body)
            return
        if path == "/api/knowledge/reindex":
            force = bool(body.get("force", False))
            stats = rag_engine.reindex_all(force=force)
            self._send_json({"ok": True, "stats": stats, "documents": rag_engine.list_documents()})
            return
        if path == "/api/knowledge/toggle_iphone_dirs":
            enabled = bool(body.get("enabled", True))
            settings = rag_engine.load_settings()
            settings["index_iphone_dirs"] = enabled
            rag_engine.save_settings(settings)
            stats = rag_engine.reindex_all(force=False)
            self._send_json({"ok": True, "stats": stats, "documents": rag_engine.list_documents()})
            return

        self.send_error(HTTPStatus.NOT_FOUND)

    def do_DELETE(self) -> None:
        parsed = urllib.parse.urlparse(self.path)
        if parsed.path == "/api/knowledge/doc":
            qs = urllib.parse.parse_qs(parsed.query)
            try:
                doc_id = int((qs.get("id") or ["0"])[0])
            except ValueError:
                self._send_json({"ok": False, "error": "Invalid doc id"}, status=400)
                return
            res = rag_engine.delete_uploaded_doc(doc_id)
            self._send_json(res, status=200 if res.get("ok") else 400)
            return
        self.send_error(HTTPStatus.NOT_FOUND)

    def _serve_file(self, file_path: Path) -> None:
        ctype, _ = mimetypes.guess_type(str(file_path))
        if not ctype:
            ctype = "application/octet-stream"
        if ctype.startswith("text/") or ctype in {"application/javascript", "application/json"}:
            ctype += "; charset=utf-8"
        data = file_path.read_bytes()
        self.send_response(HTTPStatus.OK)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-cache")
        self.end_headers()
        self.wfile.write(data)

    def _handle_ocr(self, body: dict[str, Any]) -> None:
        b64 = str(body.get("image_b64", ""))
        if not b64:
            self._send_json({"ok": False, "error": "Missing image_b64"}, status=400)
            return
        try:
            img_bytes, ext = _decode_b64_payload(b64)
        except Exception as exc:
            self._send_json({"ok": False, "error": f"Bad base64 image: {exc}"}, status=400)
            return

        lang = str(body.get("lang", "eng+rus"))
        psm = int(body.get("psm", 3) or 3)
        result = run_ocr_image_bytes(img_bytes, lang=lang, psm=psm, suffix=ext)
        self._send_json(result, status=200 if result.get("ok") else 500)

    def _handle_upload(self, body: dict[str, Any]) -> None:
        filename = _sanitize_filename(str(body.get("filename", "")))
        b64 = str(body.get("content_b64", ""))
        if not filename or not b64:
            self._send_json({"ok": False, "error": "Missing filename or content_b64"}, status=400)
            return

        ext = Path(filename).suffix.lower()
        if ext not in config.ALL_SUPPORTED_EXTS:
            self._send_json(
                {
                    "ok": False,
                    "error": f"Unsupported file type '{ext}'. Allowed: {', '.join(sorted(config.ALL_SUPPORTED_EXTS))}",
                },
                status=400,
            )
            return

        try:
            raw_bytes, _ = _decode_b64_payload(b64)
        except Exception as exc:
            self._send_json({"ok": False, "error": f"Invalid file encoding: {exc}"}, status=400)
            return

        config.ensure_dirs()
        dest = config.UPLOADS_DIR / filename
        dest.write_bytes(raw_bytes)
        try:
            rag_engine.index_file(dest, source_group="uploaded", force=True)
        except Exception as exc:
            self._send_json({"ok": False, "error": f"Indexing failed: {exc}"}, status=500)
            return

        self._send_json(
            {
                "ok": True,
                "filename": filename,
                "size_bytes": len(raw_bytes),
                "stats": rag_engine.get_stats(),
                "documents": rag_engine.list_documents(),
            }
        )

    def _start_sse(self) -> None:
        self.send_response(HTTPStatus.OK)
        self.send_header("Content-Type", "text/event-stream; charset=utf-8")
        self.send_header("Cache-Control", "no-cache")
        self.send_header("Connection", "close")
        self.send_header("X-Accel-Buffering", "no")
        self.end_headers()

    def _handle_ask_stream(self, body: dict[str, Any]) -> None:
        question = str(body.get("question", "")).strip()
        ocr_text = str(body.get("ocr_text", "")).strip()
        answer_lang = str(body.get("answer_lang", "en"))
        task_mode = str(body.get("task_mode", "solve"))
        use_rag = bool(body.get("use_rag", True))
        history = body.get("history") or []
        image_b64 = body.get("image_b64")
        use_vision = bool(body.get("use_vision", False))

        search_text = f"{question}\n{ocr_text}".strip()
        sources = rag_engine.search_multiquestion(search_text, limit=5) if (use_rag and search_text) else []

        self._start_sse()
        self._send_sse_event(
            "sources",
            {
                "sources": [
                    {
                        "doc_name": s["doc_name"],
                        "heading": s["heading"],
                        "source_group": s["source_group"],
                        "snippet": s["content"][:280],
                    }
                    for s in sources
                ]
            },
        )

        llm_status = check_llm_health()
        if not llm_status["online"]:
            fallback = format_offline_rag_fallback(sources, answer_lang)
            self._send_sse_event("token", {"text": fallback})
            self._send_sse_event("done", {"llm_online": False})
            return

        vision_active = bool(use_vision and llm_status.get("vision_ready") and image_b64)
        messages = build_messages(
            question=question,
            ocr_text=ocr_text,
            sources=sources,
            history=history,
            answer_lang=answer_lang,
            task_mode=task_mode,
            image_b64=str(image_b64) if image_b64 else None,
            vision_enabled=vision_active,
        )

        try:
            for tok in stream_chat_completion(messages, temperature=0.15, max_tokens=1200):
                self._send_sse_event("token", {"text": tok})
            self._send_sse_event("done", {"llm_online": True, "vision_used": vision_active})
        except Exception as exc:
            self._send_sse_event("error", {"error": f"LLM stream error: {exc}"})
            self._send_sse_event("done", {"llm_online": False})

    def _handle_translate_stream(self, body: dict[str, Any]) -> None:
        text = str(body.get("text", "")).strip()
        target_lang = str(body.get("target_lang", "ru"))
        if not text:
            self._send_json({"ok": False, "error": "Nothing to translate"}, status=400)
            return

        # Pull glossary matches for technical terms in the text to boost translation precision
        glossary_hits = [
            s
            for s in rag_engine.search(text[:500], limit=3)
            if "glossary" in s["doc_name"].lower()
        ]

        self._start_sse()
        llm_status = check_llm_health()
        if not llm_status["online"]:
            msg = (
                "⚠️ Локальная LLM не запущена — запустите `./start.sh` для офлайн-перевода."
                if target_lang == "ru"
                else "⚠️ Local LLM is offline — run `./start.sh` for offline translation."
            )
            self._send_sse_event("token", {"text": msg})
            self._send_sse_event("done", {"llm_online": False})
            return

        mode = "translate_ru" if target_lang == "ru" else "translate_en"
        lang_key = "ru" if target_lang == "ru" else "en"
        if target_lang == "ru":
            prompt = (
                "Переведи следующий текст по стальным конструкциям на русский язык "
                "(сохрани все формулы, числа, единицы и обозначения GB 50017):\n\n"
                f"{text[:3000]}"
            )
        else:
            prompt = (
                "Translate this Steel Structures text accurately into English "
                "(keep all formulas, numbers, units, and GB 50017 symbols intact):\n\n"
                f"{text[:3000]}"
            )
        messages = build_messages(
            question=prompt,
            ocr_text="",
            sources=glossary_hits,
            history=[],
            answer_lang=lang_key,
            task_mode=mode,
        )

        try:
            for tok in stream_chat_completion(messages, temperature=0.15, max_tokens=1250):
                self._send_sse_event("token", {"text": tok})
            self._send_sse_event("done", {"llm_online": True})
        except Exception as exc:
            self._send_sse_event("error", {"error": f"Translation error: {exc}"})
            self._send_sse_event("done", {"llm_online": False})


def run_server() -> None:
    config.ensure_dirs()
    stats = rag_engine.reindex_all(force=False)
    print(
        f"[localAI] Knowledge index ready: {stats['documents']} docs, {stats['chunks']} chunks "
        f"({stats['duration_ms']} ms)",
        flush=True,
    )
    server = ThreadingHTTPServer((config.WEB_HOST, config.WEB_PORT), LocalAIHandler)
    print(f"[localAI] Web UI listening on http://localhost:{config.WEB_PORT}", flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\n[localAI] Shutting down web server...", flush=True)
    finally:
        server.server_close()


if __name__ == "__main__":
    run_server()
