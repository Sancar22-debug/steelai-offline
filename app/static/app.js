(() => {
  "use strict";

  const I18N = {
    en: {
      tab_scan: "📷 Scan & Ask",
      tab_search: "⚡ Instant Notes",
      tab_data: "📚 My Data",
      photo_title: "1. Photo & Offline OCR",
      btn_camera: "📷 Take Photo",
      btn_library: "🖼️ Photo Library",
      flt_doc: "Auto B&W Doc",
      flt_contrast: "High Contrast",
      flt_gray: "Grayscale",
      flt_orig: "Original",
      lbl_contrast: "Contrast",
      lbl_crop_tb: "Crop Top/Bottom",
      lbl_crop_lr: "Crop Left/Right",
      btn_ocr_solve: "⚡ OCR + Solve Now",
      btn_run_ocr: "🔍 OCR Only",
      btn_ocr_ru: "🇷🇺 OCR + Translate RU",
      lbl_vision: "Send image directly to Vision AI (SmolVLM)",
      lbl_ocr_text: "Extracted / Pasted Problem Text (editable)",
      btn_clear: "Clear",
      ph_ocr: "Take a photo or paste any Steel Structures problem / question here…",
      ai_title: "2. Offline AI Tutor (GB 50017 + RU/EN)",
      btn_new_chat: "New Chat",
      lbl_use_rag: "Use Study Notes (RAG)",
      mode_solve: "🧮 Solve Step-by-Step",
      mode_explain: "💡 Explain Simply",
      mode_formulas: "📐 Formulas Only",
      mode_tr_ru: "🇷🇺 Translate → RU",
      empty_chat:
        "Snap a textbook problem or ask anything about Steel Structures (English or Russian). All bundled notes, Examples 5-1 to 8-3, and GB 50017 tables are searched offline automatically.",
      ph_question: "Ask a question or follow-up (EN or Русский)…",
      btn_ask: "Ask AI",
      search_title: "Instant Offline Study Search (<10 ms)",
      search_sub:
        "Works in English and Russian — searches Thinking Questions, Worked Examples 5-1 to 8-3, GB 50017 Tables, and Glossary immediately without waiting for the LLM.",
      ph_search: "e.g. Example 7-2, fillet weld, балка устойчивость, Q355, φb…",
      btn_search: "Search",
      kb_title: "Custom Knowledge Base (Local RAG)",
      btn_reindex: "↻ Re-index",
      btn_upload: "➕ Upload PDF / TXT / MD / CSV / JSON / Photo",
      lbl_iphone_dirs: "Auto-index Swipterm folders (/home/iphone/files/{courses,notes,inbox})",
      lbl_indexed_docs: "Indexed Documents",
      lbl_bundled_pdfs: "Original Reference PDFs",
      sys_title: "Device & Swipterm Health",
    },
    ru: {
      tab_scan: "📷 Фото и ИИ",
      tab_search: "⚡ Поиск и формулы",
      tab_data: "📚 База знаний",
      photo_title: "1. Фото и офлайн OCR",
      btn_camera: "📷 Сделать фото",
      btn_library: "🖼️ Галерея",
      flt_doc: "Ч/Б Документ",
      flt_contrast: "Контраст+",
      flt_gray: "Чёрно-белое",
      flt_orig: "Оригинал",
      lbl_contrast: "Контраст",
      lbl_crop_tb: "Обрезка верх/низ",
      lbl_crop_lr: "Обрезка лево/право",
      btn_ocr_solve: "⚡ Распознать и решить",
      btn_run_ocr: "🔍 Только текст (OCR)",
      btn_ocr_ru: "🇷🇺 Фото → Перевод RU",
      lbl_vision: "Отправить фото напрямую в Vision ИИ (SmolVLM)",
      lbl_ocr_text: "Распознанный / вставленный текст задачи (можно править)",
      btn_clear: "Очистить",
      ph_ocr: "Сделайте фото или вставьте текст задачи по стальным конструкциям…",
      ai_title: "2. Офлайн ИИ-помощник (GB 50017 + RU/EN)",
      btn_new_chat: "Новый чат",
      lbl_use_rag: "Искать в конспектах (RAG)",
      mode_solve: "🧮 Решить пошагово",
      mode_explain: "💡 Объяснить просто",
      mode_formulas: "📐 Только формулы",
      mode_tr_ru: "🇷🇺 Перевод → RU",
      empty_chat:
        "Сфотографируйте задачу или задайте вопрос на русском или английском. Примеры 5-1…8-3, таблицы GB 50017 и словарь терминов ищутся офлайн автоматически.",
      ph_question: "Задайте вопрос (на русском или English)…",
      btn_ask: "Спросить",
      search_title: "Мгновенный офлайн-поиск (<10 мс)",
      search_sub:
        "Работает на русском и английском — ищет вопросы к экзамену, примеры 5-1…8-3, таблицы GB 50017 и словарь без ожидания LLM.",
      ph_search: "напр. Example 7-2, угловой шов, балка устойчивость, Q355…",
      btn_search: "Найти",
      kb_title: "Моя база знаний (Локальный RAG)",
      btn_reindex: "↻ Переиндексировать",
      btn_upload: "➕ Загрузить PDF / TXT / MD / CSV / JSON / Фото",
      lbl_iphone_dirs: "Авто-индекс папок Swipterm (/home/iphone/files/{courses,notes,inbox})",
      lbl_indexed_docs: "Проиндексированные файлы",
      lbl_bundled_pdfs: "Исходные PDF-файлы курса",
      sys_title: "Состояние iPhone / Swipterm",
    },
  };

  const state = {
    uiLang: localStorage.getItem("steelai_ui_lang") || "en",
    answerLang: localStorage.getItem("steelai_ans_lang") || "bilingual",
    taskMode: "solve",
    history: [],
    rawImage: null,
    rotation: 0,
    visionReady: false,
    busy: false,
  };

  const $ = (id) => document.getElementById(id);

  function applyUILang() {
    const dict = I18N[state.uiLang] || I18N.en;
    document.querySelectorAll("[data-i18n]").forEach((el) => {
      const k = el.getAttribute("data-i18n");
      if (dict[k]) el.textContent = dict[k];
    });
    document.querySelectorAll("[data-i18n-ph]").forEach((el) => {
      const k = el.getAttribute("data-i18n-ph");
      if (dict[k]) el.setAttribute("placeholder", dict[k]);
    });
    $("ui-lang-btn").textContent = state.uiLang === "en" ? "🇷🇺 RU" : "🇬🇧 EN";
  }

  function setAnswerLangUI(lang) {
    state.answerLang = lang;
    localStorage.setItem("steelai_ans_lang", lang);
    document.querySelectorAll("#ans-lang-group .seg").forEach((b) => {
      b.classList.toggle("active", b.dataset.val === lang);
    });
  }

  // Lightweight safe Markdown renderer (headings, bold, inline code, bullets, line breaks)
  function renderMarkdown(md) {
    const esc = (s) =>
      s
        .replace(/&/g, "&amp;")
        .replace(/</g, "&lt;")
        .replace(/>/g, "&gt;");
    const lines = esc(md || "").split("\n");
    let html = "";
    let inList = false;

    for (const rawLine of lines) {
      const line = rawLine.trimEnd();
      if (/^#{1,3}\s+/.test(line)) {
        if (inList) {
          html += "</ul>";
          inList = false;
        }
        html += `<p><strong>${formatInline(line.replace(/^#{1,3}\s+/, ""))}</strong></p>`;
      } else if (/^[-*•]\s+/.test(line)) {
        if (!inList) {
          html += "<ul>";
          inList = true;
        }
        html += `<li>${formatInline(line.replace(/^[-*•]\s+/, ""))}</li>`;
      } else if (!line.trim()) {
        if (inList) {
          html += "</ul>";
          inList = false;
        }
      } else {
        if (inList) {
          html += "</ul>";
          inList = false;
        }
        html += `<p>${formatInline(line)}</p>`;
      }
    }
    if (inList) html += "</ul>";
    return html || "<p></p>";
  }

  function formatInline(s) {
    return s
      .replace(/`([^`]+)`/g, "<code>$1</code>")
      .replace(/\*\*([^*]+)\*\*/g, "<strong>$1</strong>")
      .replace(/_([^_]+)_/g, "<em>$1</em>");
  }

  // Tabs
  document.querySelectorAll(".tab").forEach((btn) => {
    btn.addEventListener("click", () => {
      document.querySelectorAll(".tab").forEach((b) => b.classList.remove("active"));
      document.querySelectorAll(".panel").forEach((p) => p.classList.remove("active"));
      btn.classList.add("active");
      $("panel-" + btn.dataset.tab).classList.add("active");
      if (btn.dataset.tab === "data") loadStatusAndDocs();
      if (btn.dataset.tab === "search" && !$("search-results").innerHTML.trim()) {
        runInstantSearch("GB 50017");
      }
    });
  });

  $("ui-lang-btn").addEventListener("click", () => {
    state.uiLang = state.uiLang === "en" ? "ru" : "en";
    localStorage.setItem("steelai_ui_lang", state.uiLang);
    applyUILang();
  });

  document.querySelectorAll("#ans-lang-group .seg").forEach((btn) => {
    btn.addEventListener("click", () => setAnswerLangUI(btn.dataset.val));
  });

  document.querySelectorAll("#task-mode-group .chip").forEach((btn) => {
    btn.addEventListener("click", () => {
      document.querySelectorAll("#task-mode-group .chip").forEach((b) => b.classList.remove("active"));
      btn.classList.add("active");
      state.taskMode = btn.dataset.val;
    });
  });

  // ===== HTML5 Canvas Image Preprocessor =====
  function handleImageSelect(file) {
    if (!file) return;
    const reader = new FileReader();
    reader.onload = () => {
      const img = new Image();
      img.onload = () => {
        state.rawImage = img;
        state.rotation = 0;
        $("sl-crop-tb").value = "0";
        $("sl-crop-lr").value = "0";
        $("canvas-studio").classList.remove("hidden");
        renderCanvas();
      };
      img.src = reader.result;
    };
    reader.readAsDataURL(file);
  }

  function renderCanvas() {
    const img = state.rawImage;
    if (!img) return;
    const canvas = $("preview-canvas");
    const ctx = canvas.getContext("2d", { willReadFrequently: true });

    // Step 1: Rotate on offscreen canvas and cap max side to 1600px for crisp fast OCR
    const rot = ((state.rotation % 360) + 360) % 360;
    const swapped = rot === 90 || rot === 270;
    const rawW = swapped ? img.height : img.width;
    const rawH = swapped ? img.width : img.height;
    const scale = Math.min(1, 1600 / Math.max(rawW, rawH));
    const fullW = Math.max(1, Math.round(rawW * scale));
    const fullH = Math.max(1, Math.round(rawH * scale));

    const off = document.createElement("canvas");
    off.width = fullW;
    off.height = fullH;
    const octx = off.getContext("2d");
    octx.translate(fullW / 2, fullH / 2);
    octx.rotate((rot * Math.PI) / 180);
    const drawW = swapped ? fullH : fullW;
    const drawH = swapped ? fullW : fullH;
    octx.drawImage(img, -drawW / 2, -drawH / 2, drawW, drawH);

    // Step 2: Crop edges based on sliders
    const cropTB = Number($("sl-crop-tb").value) / 100;
    const cropLR = Number($("sl-crop-lr").value) / 100;
    const sx = Math.round(fullW * cropLR);
    const sy = Math.round(fullH * cropTB);
    const sw = Math.max(40, fullW - sx * 2);
    const sh = Math.max(40, fullH - sy * 2);

    canvas.width = sw;
    canvas.height = sh;
    ctx.drawImage(off, sx, sy, sw, sh, 0, 0, sw, sh);

    // Step 3: Pixel-level preprocessing for clean OCR
    const filter = $("filter-mode").value;
    const contrastPct = Number($("sl-contrast").value) / 100;
    if (filter !== "orig") {
      const imgData = ctx.getImageData(0, 0, sw, sh);
      const d = imgData.data;
      for (let i = 0; i < d.length; i += 4) {
        let gray = 0.299 * d[i] + 0.587 * d[i + 1] + 0.114 * d[i + 2];
        gray = (gray - 128) * contrastPct + 128;
        if (filter === "doc") {
          gray = gray > 142 ? 255 : gray < 95 ? 0 : gray;
        } else if (filter === "contrast") {
          gray = Math.max(0, Math.min(255, (gray - 128) * 1.25 + 128));
        } else {
          gray = Math.max(0, Math.min(255, gray));
        }
        d[i] = d[i + 1] = d[i + 2] = gray;
      }
      ctx.putImageData(imgData, 0, 0);
    }
  }

  $("input-camera").addEventListener("change", (e) => handleImageSelect(e.target.files[0]));
  $("input-library").addEventListener("change", (e) => handleImageSelect(e.target.files[0]));
  $("btn-rot-l").addEventListener("click", () => {
    state.rotation -= 90;
    renderCanvas();
  });
  $("btn-rot-r").addEventListener("click", () => {
    state.rotation += 90;
    renderCanvas();
  });
  ["filter-mode", "sl-contrast", "sl-crop-tb", "sl-crop-lr"].forEach((id) => {
    $(id).addEventListener("input", renderCanvas);
  });
  $("btn-clear-img").addEventListener("click", () => {
    state.rawImage = null;
    $("canvas-studio").classList.add("hidden");
    $("input-camera").value = "";
    $("input-library").value = "";
  });

  // ===== OCR Execution =====
  async function executeOCR() {
    if (!state.rawImage) return null;
    const buttons = [$("btn-run-ocr"), $("btn-ocr-and-solve"), $("btn-ocr-and-ru")];
    buttons.forEach((b) => b && (b.disabled = true));
    $("ocr-meta").textContent = "Running offline Tesseract OCR…";
    try {
      const dataUrl = $("preview-canvas").toDataURL("image/png");
      const res = await fetch("/api/ocr", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          image_b64: dataUrl,
          lang: $("ocr-lang").value,
          psm: 6,
        }),
      });
      const json = await res.json();
      if (!json.ok) {
        $("ocr-meta").textContent = "OCR error: " + (json.error || "failed");
        return null;
      }
      $("ocr-text").value = json.text || "";
      $("ocr-meta").textContent = `OCR done in ${json.duration_ms} ms (lang: ${json.lang_used})`;
      return json.text || "";
    } catch (err) {
      $("ocr-meta").textContent = "OCR request failed: " + err.message;
      return null;
    } finally {
      buttons.forEach((b) => b && (b.disabled = false));
    }
  }

  $("btn-run-ocr").addEventListener("click", () => executeOCR());

  $("btn-ocr-and-solve").addEventListener("click", async () => {
    const text = await executeOCR();
    if (text && text.trim()) {
      await askAI("");
    } else if (state.visionReady && $("chk-vision").checked) {
      await askAI("Solve and explain the engineering problem shown in this image.");
    }
  });

  $("btn-ocr-and-ru").addEventListener("click", async () => {
    const text = await executeOCR();
    if (text && text.trim()) {
      await streamTranslation(text, "ru", "Фото → Перевод на русский");
    }
  });

  $("btn-ocr-clear").addEventListener("click", () => {
    $("ocr-text").value = "";
    $("ocr-meta").textContent = "";
  });

  $("btn-ocr-ru").addEventListener("click", () => {
    const txt = $("ocr-text").value.trim();
    if (txt) streamTranslation(txt, "ru", "OCR → Русский");
  });
  $("btn-ocr-en").addEventListener("click", () => {
    const txt = $("ocr-text").value.trim();
    if (txt) streamTranslation(txt, "en", "OCR → English");
  });

  // ===== Streaming SSE Helper =====
  async function consumeSSE(url, payload, onEvent) {
    const resp = await fetch(url, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload),
    });
    if (!resp.ok || !resp.body) {
      throw new Error(`HTTP ${resp.status}`);
    }
    const reader = resp.body.getReader();
    const decoder = new TextDecoder("utf-8");
    let buffer = "";

    while (true) {
      const { value, done } = await reader.read();
      if (done) break;
      buffer += decoder.decode(value, { stream: true });
      const parts = buffer.split("\n\n");
      buffer = parts.pop() || "";
      for (const rawBlock of parts) {
        let evName = "message";
        let dataStr = "";
        for (const line of rawBlock.split("\n")) {
          if (line.startsWith("event:")) evName = line.slice(6).trim();
          else if (line.startsWith("data:")) dataStr += line.slice(5).trim();
        }
        if (dataStr) {
          try {
            onEvent(evName, JSON.parse(dataStr));
          } catch (_) {}
        }
      }
    }
  }

  function appendMessage(role, initialText = "") {
    const thread = $("chat-thread");
    const empty = thread.querySelector(".empty-chat");
    if (empty) empty.remove();

    const wrap = document.createElement("div");
    wrap.className = "msg " + (role === "user" ? "msg-user" : "msg-ai");

    const body = document.createElement("div");
    body.className = "msg-body";
    body.innerHTML = renderMarkdown(initialText);
    wrap.appendChild(body);

    const sourcesEl = document.createElement("div");
    sourcesEl.className = "sources-wrap hidden";
    wrap.appendChild(sourcesEl);

    const actionsEl = document.createElement("div");
    actionsEl.className = "msg-actions hidden";
    wrap.appendChild(actionsEl);

    thread.appendChild(wrap);
    wrap.scrollIntoView({ behavior: "smooth", block: "end" });
    return { wrap, body, sourcesEl, actionsEl };
  }

  function attachAIActions(actionsEl, rawText) {
    actionsEl.innerHTML = "";
    actionsEl.classList.remove("hidden");

    const copyBtn = document.createElement("button");
    copyBtn.className = "btn-mini";
    copyBtn.type = "button";
    copyBtn.textContent = "📋 Copy";
    copyBtn.onclick = async () => {
      try {
        await navigator.clipboard.writeText(rawText);
        copyBtn.textContent = "✓ Copied";
        setTimeout(() => (copyBtn.textContent = "📋 Copy"), 1200);
      } catch (_) {}
    };

    const ruBtn = document.createElement("button");
    ruBtn.className = "btn-mini";
    ruBtn.type = "button";
    ruBtn.textContent = "🇷🇺 → RU";
    ruBtn.onclick = () => streamTranslation(rawText, "ru", "Перевод ответа → Русский");

    const enBtn = document.createElement("button");
    enBtn.className = "btn-mini";
    enBtn.type = "button";
    enBtn.textContent = "🇬🇧 → EN";
    enBtn.onclick = () => streamTranslation(rawText, "en", "Translate → English");

    actionsEl.append(copyBtn, ruBtn, enBtn);
  }

  async function askAI(questionOverride = null) {
    if (state.busy) return;
    const question = (questionOverride !== null ? questionOverride : $("question-input").value).trim();
    const ocrText = $("ocr-text").value.trim();
    const useVision = Boolean(state.visionReady && state.rawImage && $("chk-vision").checked);

    if (!question && !ocrText && !useVision) return;

    state.busy = true;
    $("btn-send").disabled = true;
    if (questionOverride === null) $("question-input").value = "";

    const displayUser = question || (ocrText ? "Solve / explain extracted OCR problem" : "Analyze photo");
    appendMessage("user", displayUser);

    const aiMsg = appendMessage("assistant", "…");
    let fullText = "";

    let imgB64 = null;
    if (useVision && state.rawImage) {
      imgB64 = $("preview-canvas").toDataURL("image/jpeg", 0.82);
    }

    try {
      await consumeSSE(
        "/api/ask",
        {
          question,
          ocr_text: ocrText,
          history: state.history.slice(-4),
          answer_lang: state.answerLang,
          task_mode: state.taskMode,
          use_rag: $("chk-rag").checked,
          use_vision: useVision,
          image_b64: imgB64,
        },
        (ev, data) => {
          if (ev === "sources" && Array.isArray(data.sources) && data.sources.length) {
            aiMsg.sourcesEl.classList.remove("hidden");
            aiMsg.sourcesEl.innerHTML = data.sources
              .map((s) => `<span class="source-pill">📄 ${escapeHtml(s.heading || s.doc_name)}</span>`)
              .join("");
          } else if (ev === "token") {
            fullText += data.text || "";
            aiMsg.body.innerHTML = renderMarkdown(fullText);
          } else if (ev === "error") {
            fullText += `\n\n⚠️ ${data.error || "Error"}`;
            aiMsg.body.innerHTML = renderMarkdown(fullText);
          }
        }
      );

      if (fullText.trim()) {
        state.history.push({ role: "user", content: displayUser });
        state.history.push({ role: "assistant", content: fullText.slice(0, 900) });
        attachAIActions(aiMsg.actionsEl, fullText);
      }
    } catch (err) {
      aiMsg.body.innerHTML = renderMarkdown("⚠️ Request error: " + err.message);
    } finally {
      state.busy = false;
      $("btn-send").disabled = false;
    }
  }

  async function streamTranslation(text, targetLang, label) {
    if (state.busy) return;
    state.busy = true;
    $("btn-send").disabled = true;

    appendMessage("user", `🌐 ${label}`);
    const aiMsg = appendMessage("assistant", "…");
    let fullText = "";

    try {
      await consumeSSE(
        "/api/translate",
        { text, target_lang: targetLang },
        (ev, data) => {
          if (ev === "token") {
            fullText += data.text || "";
            aiMsg.body.innerHTML = renderMarkdown(fullText);
          } else if (ev === "error") {
            fullText += `\n\n⚠️ ${data.error || "Error"}`;
            aiMsg.body.innerHTML = renderMarkdown(fullText);
          }
        }
      );
      if (fullText.trim()) attachAIActions(aiMsg.actionsEl, fullText);
    } catch (err) {
      aiMsg.body.innerHTML = renderMarkdown("⚠️ Translation failed: " + err.message);
    } finally {
      state.busy = false;
      $("btn-send").disabled = false;
    }
  }

  $("ask-form").addEventListener("submit", (e) => {
    e.preventDefault();
    askAI();
  });

  $("btn-new-chat").addEventListener("click", () => {
    state.history = [];
    $("chat-thread").innerHTML = `<div class="empty-chat">${escapeHtml(I18N[state.uiLang].empty_chat)}</div>`;
  });

  // ===== Instant Search Tab =====
  async function runInstantSearch(q) {
    const query = (q || "").trim();
    if (!query) return;
    $("instant-search-input").value = query;
    $("search-results").innerHTML = `<div class="meta-line">Searching…</div>`;
    try {
      const resp = await fetch(`/api/knowledge/search?q=${encodeURIComponent(query)}&limit=8`);
      const json = await resp.json();
      const hits = json.results || [];
      if (!hits.length) {
        $("search-results").innerHTML = `<div class="empty-chat">No matches found.</div>`;
        return;
      }
      $("search-results").innerHTML = "";
      for (const h of hits) {
        const card = document.createElement("div");
        card.className = "result-card";
        card.innerHTML = `
          <div class="result-head">
            <span class="result-title">${escapeHtml(h.heading || h.doc_name)}</span>
            <span class="result-doc">${escapeHtml(h.doc_name)}</span>
          </div>
          <div class="result-body">${escapeHtml(h.content)}</div>
          <div class="msg-actions"></div>
        `;
        const act = card.querySelector(".msg-actions");
        const askBtn = document.createElement("button");
        askBtn.className = "btn-mini";
        askBtn.textContent = "🤖 Explain with AI";
        askBtn.onclick = () => {
          document.querySelector('.tab[data-tab="scan"]').click();
          $("ocr-text").value = `${h.heading}\n\n${h.content}`;
          askAI(`Explain "${h.heading}" simply with formulas.`);
        };
        const trBtn = document.createElement("button");
        trBtn.className = "btn-mini";
        trBtn.textContent = "🇷🇺 → RU";
        trBtn.onclick = () => {
          document.querySelector('.tab[data-tab="scan"]').click();
          streamTranslation(h.content, "ru", `Перевод: ${h.heading}`);
        };
        act.append(askBtn, trBtn);
        $("search-results").appendChild(card);
      }
    } catch (err) {
      $("search-results").innerHTML = `<div class="empty-chat">Error: ${escapeHtml(err.message)}</div>`;
    }
  }

  $("btn-instant-search").addEventListener("click", () => runInstantSearch($("instant-search-input").value));
  $("instant-search-input").addEventListener("keydown", (e) => {
    if (e.key === "Enter") {
      e.preventDefault();
      runInstantSearch($("instant-search-input").value);
    }
  });
  document.querySelectorAll(".topic-btn").forEach((b) => {
    b.addEventListener("click", () => runInstantSearch(b.dataset.q));
  });

  // ===== Knowledge Base Upload & Status =====
  $("input-upload").addEventListener("change", async (e) => {
    const files = Array.from(e.target.files || []);
    if (!files.length) return;
    $("upload-status").textContent = `Uploading & indexing ${files.length} file(s)…`;
    for (const file of files) {
      try {
        const b64 = await readFileAsDataURL(file);
        const resp = await fetch("/api/knowledge/upload", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({ filename: file.name, content_b64: b64 }),
        });
        const json = await resp.json();
        if (!json.ok) {
          $("upload-status").textContent = `Failed ${file.name}: ${json.error}`;
        } else {
          $("upload-status").textContent = `Indexed ${file.name} (${json.stats.chunks} total chunks)`;
        }
      } catch (err) {
        $("upload-status").textContent = `Error uploading ${file.name}: ${err.message}`;
      }
    }
    e.target.value = "";
    loadStatusAndDocs();
  });

  $("btn-reindex").addEventListener("click", async () => {
    $("upload-status").textContent = "Re-indexing all folders…";
    const resp = await fetch("/api/knowledge/reindex", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ force: false }),
    });
    const json = await resp.json();
    $("upload-status").textContent = `Done: ${json.stats.documents} docs, ${json.stats.chunks} chunks (${json.stats.duration_ms} ms)`;
    loadStatusAndDocs();
  });

  $("chk-iphone-dirs").addEventListener("change", async () => {
    const enabled = $("chk-iphone-dirs").checked;
    await fetch("/api/knowledge/toggle_iphone_dirs", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ enabled }),
    });
    loadStatusAndDocs();
  });

  function readFileAsDataURL(file) {
    return new Promise((resolve, reject) => {
      const r = new FileReader();
      r.onload = () => resolve(r.result);
      r.onerror = () => reject(new Error("File read failed"));
      r.readAsDataURL(file);
    });
  }

  function escapeHtml(s) {
    return String(s || "")
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  function fmtSize(bytes) {
    if (bytes < 1024) return `${bytes} B`;
    if (bytes < 1024 * 1024) return `${(bytes / 1024).toFixed(1)} KB`;
    return `${(bytes / (1024 * 1024)).toFixed(2)} MB`;
  }

  async function loadStatusAndDocs() {
    try {
      const [stResp, kbResp] = await Promise.all([fetch("/api/status"), fetch("/api/knowledge")]);
      const st = await stResp.json();
      const kb = await kbResp.json();

      const mem = st.memory || {};
      const llm = st.llm || {};
      const ocr = st.ocr || {};
      const rag = st.rag || {};

      state.visionReady = Boolean(llm.vision_ready);
      $("vision-opt").classList.toggle("hidden", !state.visionReady);

      const llmBadge = llm.online ? `🟢 LLM Online (${llm.profile})` : `🟡 RAG-Only (LLM offline)`;
      const ramTxt = mem.total_mb ? `${mem.available_mb}/${mem.total_mb} MB free` : "";
      $("status-line").textContent = `${llmBadge} • ${rag.chunks || 0} chunks${ramTxt ? " • " + ramTxt : ""}`;

      $("chk-iphone-dirs").checked = Boolean(rag.index_iphone_dirs);

      // System stats grid
      $("sys-stats").innerHTML = `
        <div class="stat-box"><div class="stat-label">Local LLM</div><div class="stat-val">${llm.online ? "Online (" + escapeHtml(llm.profile) + ")" : "Offline"}</div></div>
        <div class="stat-box"><div class="stat-label">VM RAM</div><div class="stat-val">${mem.available_mb || "?"} / ${mem.total_mb || "?"} MB</div></div>
        <div class="stat-box"><div class="stat-label">OCR Packs</div><div class="stat-val">${escapeHtml((ocr.languages || []).join(", ") || "none")}</div></div>
        <div class="stat-box"><div class="stat-label">Arch / Cores</div><div class="stat-val">${escapeHtml(mem.arch || "")} (${mem.cpu_cores || "?"}c)</div></div>
      `;

      // Indexed documents list
      const docs = kb.documents || [];
      $("doc-list").innerHTML = docs.length ? "" : `<div class="meta-line">No documents indexed yet.</div>`;
      for (const d of docs) {
        const row = document.createElement("div");
        row.className = "doc-item";
        row.innerHTML = `
          <div>
            <div><strong>${escapeHtml(d.name)}</strong></div>
            <div class="doc-meta">${escapeHtml(d.source_group)} • ${d.chunk_count} chunks • ${escapeHtml(d.method)} • ${fmtSize(d.size_bytes)}</div>
          </div>
        `;
        if (d.source_group === "uploaded") {
          const del = document.createElement("button");
          del.className = "btn-mini";
          del.textContent = "🗑️";
          del.onclick = async () => {
            await fetch(`/api/knowledge/doc?id=${d.id}`, { method: "DELETE" });
            loadStatusAndDocs();
          };
          row.appendChild(del);
        }
        $("doc-list").appendChild(row);
      }

      // Bundled original PDFs
      const pdfs = st.bundled_pdfs || [];
      $("pdf-list").innerHTML = pdfs.length
        ? pdfs
            .map(
              (p) => `
          <div class="doc-item">
            <div>
              <div><strong>${escapeHtml(p.name)}</strong></div>
              <div class="doc-meta">${fmtSize(p.size_bytes)}</div>
            </div>
            <a class="btn-mini" href="${p.url}" target="_blank" rel="noopener">Open PDF</a>
          </div>`
            )
            .join("")
        : `<div class="meta-line">None</div>`;
    } catch (err) {
      $("status-line").textContent = "Offline status check failed";
    }
  }

  // Init
  applyUILang();
  setAnswerLangUI(state.answerLang);
  loadStatusAndDocs();
  setInterval(loadStatusAndDocs, 20000);
})();
