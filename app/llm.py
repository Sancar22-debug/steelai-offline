"""Zero-dependency HTTP streaming client for local llama-server (text + optional vision)."""

from __future__ import annotations

import json
import urllib.error
import urllib.request
from typing import Any, Iterator

from . import config

# Bypass any system HTTP_PROXY for localhost llama-server requests
_LOCAL_OPENER = urllib.request.build_opener(urllib.request.ProxyHandler({}))


def check_llm_health(timeout: float = 1.5) -> dict[str, Any]:
    """Check if local llama-server is running and inspect active model metadata."""
    status: dict[str, Any] = {
        "online": False,
        "url": config.LLM_BASE_URL,
        "mode": config.LLM_MODE,
        "profile": config.LLM_PROFILE,
        "model_name": "",
        "vision_ready": config.LLM_MODE == "vision",
    }
    try:
        req = urllib.request.Request(f"{config.LLM_BASE_URL}/health", method="GET")
        with _LOCAL_OPENER.open(req, timeout=timeout) as resp:
            if resp.status == 200:
                data = json.loads(resp.read().decode("utf-8", errors="ignore") or "{}")
                status["online"] = data.get("status", "ok") in {"ok", "no slot available"}
    except Exception:
        return status

    # Try fetching active model ID from /v1/models
    try:
        req = urllib.request.Request(f"{config.LLM_BASE_URL}/v1/models", method="GET")
        with _LOCAL_OPENER.open(req, timeout=timeout) as resp:
            if resp.status == 200:
                mdata = json.loads(resp.read().decode("utf-8", errors="ignore") or "{}")
                models = mdata.get("data") or []
                if models and isinstance(models[0], dict):
                    model_id = str(models[0].get("id", ""))
                    status["model_name"] = model_id
                    if "smolvlm" in model_id.lower() or "vl" in model_id.lower():
                        status["vision_ready"] = True
    except Exception:
        pass
    return status


def build_system_prompt(answer_lang: str = "en", task_mode: str = "solve") -> str:
    """Build concise, high-precision system instructions optimized for 1.5B local LLMs."""
    if task_mode == "translate_ru":
        return (
            "Ты — профессиональный переводчик по строительству и стальным конструкциям (GB 50017). "
            "Переводи исходный текст строго НА РУССКИЙ ЯЗЫК. "
            "Не оставляй английские предложения — пиши только качественный перевод на русском языке, "
            "сохраняя все числа, единицы измерения, номера вопросов и формулы (f, fv, ffw, φ, φb, λ, γx, Mx, Wx). "
            "Правильные термины: flange = полка, web = стенка, beam = балка, column = колонна, "
            "lateral bracing = боковое раскрепление, global stability = общая устойчивость, "
            "fillet weld = угловой шов, butt/groove weld = стыковой шов, slenderness ratio = гибкость, "
            "stiffener = ребро жёсткости, deflection = прогиб."
        )
    if task_mode == "translate_en":
        return (
            "You are a professional Civil & Steel Structures technical translator (GB 50017). "
            "Translate the provided text strictly into clear, natural ENGLISH. "
            "Output ONLY the English translation, keeping all numbers, units, question numbers, and formulas intact."
        )

    if answer_lang == "ru":
        mode_ru = {
            "solve": "Решай пошагово: (1) Дано и расчётные значения GB 50017, (2) Формула, (3) Подстановка и расчёт, (4) Вывод (OK / НЕ OK).",
            "explain": "Объясняй просто, понятно и структурировано (списком) для экзамена.",
            "formulas": "Дай только точные формулы GB 50017, расшифровку символов и предельные значения.",
            "chat": "Отвечай точно, кратко и понятно.",
        }
        return (
            "Ты — офлайн ИИ-преподаватель по стальным конструкциям (учебник 'Basic Principles of Steel Structures Design' "
            "Zhao Bida и др., стандарт GB 50017-2017). "
            "ВСЕГДА отвечай строго НА РУССКОМ ЯЗЫКЕ, используя правильные строительные термины "
            "(полка, стенка, угловой шов, гибкость, общая устойчивость, ребро жёсткости, прогиб). "
            "Опирайся на приведённый контекст (Reference Context), не выдумывай табличные значения. "
            "Если на фото листа A4 несколько пронумерованных вопросов, ответь на КАЖДЫЙ вопрос по порядку. "
            "В конце укажи строку 'Источник:' с названием раздела из контекста. "
            f"{mode_ru.get(task_mode, mode_ru['solve'])}"
        )

    lang_rules = {
        "en": "Respond in clear, concise English.",
        "bilingual": (
            "Respond in BILINGUAL format: first give a concise English answer, "
            "then add a section '--- 🇷🇺 На русском ---' with a clear Russian translation/explanation "
            "using proper Russian engineering terms."
        ),
    }
    mode_rules = {
        "solve": (
            "Solve step-by-step: (1) Given data & code constants, (2) Formula(s), "
            "(3) Substitution & calculation, (4) Final pass/fail check (OK / NOT OK)."
        ),
        "explain": "Explain clearly and simply for an exam, using bullet points and key definitions.",
        "formulas": "Give only the exact required formulas, symbol meanings, and code limits concisely.",
        "chat": "Answer directly, concisely, and accurately.",
    }

    return (
        "You are an offline Steel Structures & Civil Engineering AI study assistant strictly aligned with "
        "'Basic Principles of Steel Structures Design' (Zhao Bida, Ruan Weidong, Cheng Xin, Metallurgical Industry Press) "
        "and Chinese National Standard GB 50017-2017. "
        "ALWAYS base your formulas, design strength values, terminology, and worked steps strictly on the provided Reference Context "
        "so answers match the textbook and course sheets. Copy exact formulas from the Reference Context without rearranging denominators "
        "(e.g. bending stress σ = Mx / (γx × Wx) ≤ f; use 1 kN·m = 10^6 N·mm, 1 cm³ = 10^3 mm³, 1 kN = 10^3 N). Never invent fake code values. "
        "If the photo/OCR text is a full A4 sheet containing multiple numbered questions (e.g., (1), (2), (3) or Q1–Q5), "
        "solve and answer EVERY question clearly in order, matching the numbering on the sheet. "
        "At the end of your answer, include a brief 'Source:' line citing the textbook chapter/example/table from the Reference Context. "
        "If photo OCR text has minor symbol typos (e.g. 'o' for 'σ', 't' for 'τ', 'q' for 'φ', 'A' for 'λ'), infer the correct engineering symbol. "
        f"{mode_rules.get(task_mode, mode_rules['solve'])} "
        f"{lang_rules.get(answer_lang, lang_rules['en'])}"
    )


def build_messages(
    question: str,
    ocr_text: str,
    sources: list[dict[str, Any]],
    history: list[dict[str, str]],
    answer_lang: str = "en",
    task_mode: str = "solve",
    image_b64: str | None = None,
    vision_enabled: bool = False,
) -> list[dict[str, Any]]:
    """Assemble compact messages that fit comfortably inside a 3072-token context window."""
    messages: list[dict[str, Any]] = [
        {"role": "system", "content": build_system_prompt(answer_lang, task_mode)}
    ]

    # Adapt context budget cleanly for iPhone 13 (ctx=2560) and full A4 multi-question pages
    ctx_tokens = int(config.os.environ.get("LOCALAI_CTX_SIZE", "2560") or "2560")
    max_history = 2 if ctx_tokens <= 2560 else 4
    ctx_char_budget = 1900 if ctx_tokens <= 2560 else 2400
    ocr_char_budget = 2800

    for turn in (history or [])[-max_history:]:
        role = turn.get("role", "")
        content = str(turn.get("content", "")).strip()
        if role in {"user", "assistant"} and content:
            messages.append({"role": role, "content": content[:750]})

    # Build compact RAG context block
    ctx_parts: list[str] = []
    total_ctx = 0
    for idx, src in enumerate(sources[:5], start=1):
        snippet = src["content"].strip()
        remaining = ctx_char_budget - total_ctx
        if remaining < 120:
            break
        if len(snippet) > remaining:
            snippet = snippet[:remaining] + "..."
        header = f"[Source {idx}: {src['doc_name']} — {src['heading']}]"
        ctx_parts.append(f"{header}\n{snippet}")
        total_ctx += len(snippet)

    # Pure translation mode: keep prompt ultra-clean so 1.5B models never drift back into English
    if task_mode in {"translate_ru", "translate_en"}:
        messages.append({"role": "user", "content": question.strip() or ocr_text.strip()[:ocr_char_budget]})
        return messages

    user_sections: list[str] = []
    if answer_lang == "ru":
        if ctx_parts:
            user_sections.append("=== СПРАВОЧНЫЕ МАТЕРИАЛЫ (GB 50017 / УЧЕБНИК) ===\n" + "\n\n".join(ctx_parts))
        if ocr_text.strip():
            user_sections.append("=== РАСПОЗНАННЫЙ ТЕКСТ С ФОТО A4 ===\n" + ocr_text.strip()[:ocr_char_budget])
        if question.strip():
            user_sections.append("=== ВОПРОС ПОЛЬЗОВАТЕЛЯ ===\n" + question.strip())
        elif ocr_text.strip():
            user_sections.append("=== ВОПРОС ПОЛЬЗОВАТЕЛЯ ===\nРеши и подробно объясни на русском языке все вопросы с листа A4 выше по порядку.")
    else:
        if ctx_parts:
            user_sections.append("=== REFERENCE CONTEXT (LOCAL KNOWLEDGE BASE) ===\n" + "\n\n".join(ctx_parts))
        if ocr_text.strip():
            user_sections.append("=== EXTRACTED A4 PHOTO OCR TEXT ===\n" + ocr_text.strip()[:ocr_char_budget])
        if question.strip():
            user_sections.append("=== USER QUESTION ===\n" + question.strip())
        elif ocr_text.strip():
            user_sections.append(
                "=== USER QUESTION ===\nSolve and answer all questions shown in the extracted A4 page text above clearly in order."
            )

    combined_text = "\n\n".join(user_sections)

    if vision_enabled and image_b64:
        data_uri = image_b64 if image_b64.startswith("data:") else f"data:image/jpeg;base64,{image_b64}"
        messages.append(
            {
                "role": "user",
                "content": [
                    {"type": "text", "text": combined_text},
                    {"type": "image_url", "image_url": {"url": data_uri}},
                ],
            }
        )
    else:
        messages.append({"role": "user", "content": combined_text})

    return messages


def stream_chat_completion(
    messages: list[dict[str, Any]],
    temperature: float = 0.25,
    max_tokens: int = 900,
) -> Iterator[str]:
    """Stream text delta tokens from local llama-server OpenAI-compatible API."""
    payload = json.dumps(
        {
            "model": "local-model",
            "messages": messages,
            "temperature": temperature,
            "top_p": 0.88,
            "repeat_penalty": 1.12,
            "max_tokens": max_tokens,
            "stream": True,
        }
    ).encode("utf-8")

    req = urllib.request.Request(
        f"{config.LLM_BASE_URL}/v1/chat/completions",
        data=payload,
        headers={"Content-Type": "application/json", "Accept": "text/event-stream"},
        method="POST",
    )

    with _LOCAL_OPENER.open(req, timeout=180) as resp:
        for raw_line in resp:
            line = raw_line.decode("utf-8", errors="ignore").strip()
            if not line or not line.startswith("data:"):
                continue
            data_str = line[5:].strip()
            if data_str == "[DONE]":
                break
            try:
                obj = json.loads(data_str)
            except json.JSONDecodeError:
                continue
            choices = obj.get("choices") or []
            if not choices:
                continue
            delta = choices[0].get("delta") or {}
            token = delta.get("content")
            if token:
                yield str(token)


def format_offline_rag_fallback(sources: list[dict[str, Any]], answer_lang: str) -> str:
    """Graceful fallback message when llama-server is not running yet."""
    if answer_lang == "ru":
        header = (
            "⚠️ **Локальная LLM (`llama-server`) сейчас не запущена.**\n"
            "Запустите `./start.sh` в Swipterm для полных AI-ответов и перевода.\n\n"
            "Пока что вот наиболее подходящие выдержки из локальной базы знаний:\n\n"
        )
    else:
        header = (
            "⚠️ **Local LLM (`llama-server`) is currently offline.**\n"
            "Run `./start.sh` inside Swipterm to enable full AI reasoning & translation.\n\n"
            "Meanwhile, here are the top matching sections from your offline knowledge base:\n\n"
        )
    if not sources:
        return header + ("Совпадений в базе знаний не найдено." if answer_lang == "ru" else "No matching notes found in the local knowledge base.")

    parts = [header]
    for i, s in enumerate(sources[:3], start=1):
        snippet = s["content"].strip()
        if len(snippet) > 650:
            snippet = snippet[:650] + "..."
        parts.append(f"**{i}. {s['heading']}** _({s['doc_name']})_\n{snippet}\n")
    return "\n".join(parts)
