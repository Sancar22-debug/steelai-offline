"""End-to-end automated tests for SteelAI Offline (RAG, bilingual RU<->EN search, OCR, HTTP API)."""

from __future__ import annotations

import base64
import json
import tempfile
import threading
import unittest
import urllib.request
from http.server import ThreadingHTTPServer
from pathlib import Path

from app import config, ocr, rag, server


class TestSteelAIOffline(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.db_path = Path(self.tmp.name) / "test_index.db"
        self.engine = rag.LocalRAG(db_path=self.db_path)

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def test_bundled_knowledge_indexes_cleanly(self) -> None:
        stats = self.engine.reindex_all(force=True)
        self.assertGreaterEqual(stats["documents"], 5)
        self.assertGreaterEqual(stats["chunks"], 32)
        self.assertEqual(stats["errors"], [])

        # Verify Chapter 8 beam-column & S1-S4 exam tables are searchable
        ch8 = self.engine.search("beam-column in-plane beta_mx Class S4 plastic development", limit=3)
        self.assertTrue(any("05_chapter8" in h["doc_name"] for h in ch8))

    def test_exact_worked_example_retrieval(self) -> None:
        self.engine.reindex_all(force=True)
        hits = self.engine.search("Example 7-2 uniaxial symmetrical I-beam Q355", limit=3)
        self.assertTrue(hits, "Expected RAG hits for Example 7-2")
        self.assertIn("7-2", hits[0]["heading"])
        self.assertIn("0.8296", hits[0]["content"])

    def test_russian_query_retrieves_english_gb50017_content(self) -> None:
        self.engine.reindex_all(force=True)
        hits_beam = self.engine.search("как улучшить общую устойчивость балки", limit=4)
        self.assertTrue(hits_beam, "Expected hits for Russian beam stability query")
        combined = " ".join(h["content"].lower() for h in hits_beam)
        self.assertTrue("global stability" in combined or "φb" in combined or "lateral bracing" in combined)

        hits_bolt = self.engine.search("высокопрочный болт фрикционное соединение", limit=4)
        self.assertTrue(hits_bolt, "Expected hits for Russian high-strength bolt query")
        combined_b = " ".join(h["content"].lower() for h in hits_bolt)
        self.assertTrue("friction" in combined_b or "pretension" in combined_b or "фрикцион" in combined_b)

    def test_multiquestion_a4_rag_merges_topics(self) -> None:
        self.engine.reindex_all(force=True)
        a4_page = (
            "(1) What are the stresses in flange-to-web fillet welds of a plate girder?\n"
            "(2) How do high-strength friction-type bolts transfer load vs bearing-type bolts?\n"
            "(3) Write the in-plane stability equation for a beam-column with beta_mx."
        )
        hits = self.engine.search_multiquestion(a4_page, limit=5)
        self.assertGreaterEqual(len(hits), 3)
        joined = " ".join(h["content"].lower() for h in hits)
        self.assertTrue("fillet" in joined or "weld" in joined)
        self.assertTrue("friction" in joined or "bolt" in joined)

    def test_ocr_on_rendered_example_page_or_synthetic(self) -> None:
        caps = ocr.get_ocr_capabilities()
        if not caps["tesseract"]:
            self.skipTest("tesseract not installed in test environment")

        # Verify scanned PDF OCR fallback works on 1 page of the bundled scanned PDF
        scanned_pdf = config.BUNDLED_PDF_DIR / "Steel Structures Examples 5-1 to 8-3 (1).pdf"
        if scanned_pdf.exists() and caps["pdftoppm"]:
            text, method = ocr.extract_text_from_pdf(scanned_pdf, ocr_lang="eng", max_ocr_pages=1)
            self.assertTrue(method.startswith("pdf-ocr"), f"Expected pdf-ocr fallback, got {method}")
            self.assertIn("Example", text)

    def test_http_server_endpoints_and_sse(self) -> None:
        # Point server global engine to temp DB
        old_engine = server.rag_engine
        server.rag_engine = self.engine
        self.engine.reindex_all(force=True)

        httpd = ThreadingHTTPServer(("127.0.0.1", 0), server.LocalAIHandler)
        port = httpd.server_address[1]
        t = threading.Thread(target=httpd.serve_forever, daemon=True)
        t.start()
        opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
        try:
            # 1. Static HTML
            with opener.open(f"http://127.0.0.1:{port}/", timeout=5) as r:
                self.assertEqual(r.status, 200)
                html = r.read().decode("utf-8")
                self.assertIn("SteelAI", html)

            # 2. Status JSON
            with opener.open(f"http://127.0.0.1:{port}/api/status", timeout=5) as r:
                st = json.loads(r.read().decode("utf-8"))
                self.assertTrue(st["ok"])
                self.assertGreaterEqual(st["rag"]["documents"], 4)

            # 3. Instant search API (Russian query)
            url = f"http://127.0.0.1:{port}/api/knowledge/search?q=" + urllib.request.quote("угловой шов катет")
            with opener.open(url, timeout=5) as r:
                res = json.loads(r.read().decode("utf-8"))
                self.assertTrue(res["ok"])
                self.assertTrue(res["results"])

            # 4. Upload custom TXT file & verify search finds it immediately
            sample_b64 = base64.b64encode(
                b"# Custom Lecture Note\nSpecial truss factor alpha_custom = 1.777 for steel bridge.\n"
            ).decode("ascii")
            req = urllib.request.Request(
                f"http://127.0.0.1:{port}/api/knowledge/upload",
                data=json.dumps({"filename": "test_note_tmp.txt", "content_b64": sample_b64}).encode("utf-8"),
                headers={"Content-Type": "application/json"},
                method="POST",
            )
            with opener.open(req, timeout=5) as r:
                up = json.loads(r.read().decode("utf-8"))
                self.assertTrue(up["ok"])

            hits = self.engine.search("alpha_custom 1.777", limit=2)
            self.assertTrue(any("1.777" in h["content"] for h in hits))

            # Cleanup uploaded test file via DELETE API
            uploaded_doc = [d for d in self.engine.list_documents() if d["name"] == "test_note_tmp.txt"][0]
            del_req = urllib.request.Request(
                f"http://127.0.0.1:{port}/api/knowledge/doc?id={uploaded_doc['id']}",
                method="DELETE",
            )
            with opener.open(del_req, timeout=5) as r:
                dres = json.loads(r.read().decode("utf-8"))
                self.assertTrue(dres["ok"])

            # 5. Ask SSE endpoint (works cleanly in RAG-only fallback even if llama-server is offline)
            ask_req = urllib.request.Request(
                f"http://127.0.0.1:{port}/api/ask",
                data=json.dumps(
                    {
                        "question": "Explain Example 5-4 eccentric fillet weld",
                        "answer_lang": "ru",
                        "task_mode": "solve",
                        "use_rag": True,
                    }
                ).encode("utf-8"),
                headers={"Content-Type": "application/json"},
                method="POST",
            )
            with opener.open(ask_req, timeout=10) as r:
                sse_body = r.read().decode("utf-8")
                self.assertIn("event: sources", sse_body)
                self.assertIn("event: token", sse_body)
                self.assertIn("event: done", sse_body)
        finally:
            httpd.shutdown()
            httpd.server_close()
            server.rag_engine = old_engine


if __name__ == "__main__":
    unittest.main()
