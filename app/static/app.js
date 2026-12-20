(() => {
  "use strict";

  const I18N = {
    en: {
      new_chat: "New chat",
      nav_chats: "Chats",
      nav_notes: "Notes",
      nav_files: "Data",
      ph_search: "Search formulas, Ex. 7-2, балка…",
      btn_upload: "+ Add PDF / Notes / Photo",
      lbl_iphone_dirs: "Auto-index Swipterm folders",
      lbl_indexed: "Indexed Knowledge",
      btn_reindex: "Refresh",
      lbl_pdfs: "Course PDFs",
      welcome_title: "How can I help you today?",
      welcome_sub: "Offline Steel Structures AI (GB 50017) • Photo OCR • English & Русский",
      st_camera: "Snap a problem & solve step-by-step",
      st_tr_photo: "Snap English page & translate to Russian",
      st_ex72: "Walk through Example 7-2 (beam stability φb)",
      st_bolts: "High-strength bolts: friction vs bearing (GB 50017)",
      btn_crop: "✂️ Crop / B&W",
      btn_preview_ocr: "🔍 Preview OCR",
      ph_message: "Message SteelAI or snap a photo…",
      edit_title: "Enhance Photo for OCR",
      btn_done: "Done",
    },
    ru: {
      new_chat: "Новый чат",
      nav_chats: "Чаты",
      nav_notes: "Конспект",
      nav_files: "Файлы",
      ph_search: "Поиск: Example 7-2, балка, шов…",
      btn_upload: "+ Загрузить PDF / Фото / Текст",
      lbl_iphone_dirs: "Авто-индекс папок Swipterm",
      lbl_indexed: "База знаний",
      btn_reindex: "Обновить",
      lbl_pdfs: "PDF курса",
      welcome_title: "Чем помочь сегодня?",
      welcome_sub: "Офлайн ИИ по стальным конструкциям (GB 50017) • Фото OCR • RU / EN",
      st_camera: "Сфотографировать задачу и решить пошагово",
      st_tr_photo: "Сфотографировать страницу и перевести на русский",
      st_ex72: "Разобрать Пример 7-2 (общая устойчивость балки φb)",
      st_bolts: "Высокопрочные болты: фрикционные и срезные (GB 50017)",
      btn_crop: "✂️ Обрезать / ЧБ",
      btn_preview_ocr: "🔍 Текст OCR",
      ph_message: "Напишите вопрос или прикрепите фото…",
      edit_title: "Улучшить фото для OCR",
      btn_done: "Готово",
    },
  };

  const MODES = [
    { id: "solve", en: "Solve", ru: "Решить" },
    { id: "explain", en: "Explain", ru: "Объяснить" },
    { id: "formulas", en: "Formulas", ru: "Формулы" },
    { id: "translate_ru", en: "→ Russian", ru: "→ Русский" },
  ];

  const state = {
    answerLang: localStorage.getItem("steelai_ans_lang") || "bilingual",
    modeIdx: 0,
    useRag: true,
    visionReady: false,
    busy: false,
    abortCtrl: null,
    userScrolledUp: false,
    sessions: JSON.parse(localStorage.getItem("steelai_chats_v2") || "[]"),
    activeId: null,
    rawImage: null,
    rotation: 0,
    cachedOcrText: "",
    autoTranslateNextPhoto: false,
  };

  const $ = (id) => document.getElementById(id);

  function uiLangKey() {
    return state.answerLang === "ru" ? "ru" : "en";
  }

  function applyLang() {
    const k = uiLangKey();
    const dict = I18N[k];
    document.querySelectorAll("[data-i18n]").forEach((el) => {
      const key = el.getAttribute("data-i18n");
      if (dict[key]) el.textContent = dict[key];
    });
    document.querySelectorAll("[data-i18n-ph]").forEach((el) => {
      const key = el.getAttribute("data-i18n-ph");
      if (dict[key]) el.setAttribute("placeholder", dict[key]);
    });
    document.querySelectorAll("#ans-lang-group .lseg").forEach((b) => {
      b.classList.toggle("active", b.dataset.val === state.answerLang);
    });
    $("mode-pill-label").textContent = MODES[state.modeIdx][k];
  }

  function saveSessions() {
    localStorage.setItem("steelai_chats_v2", JSON.stringify(state.sessions.slice(0, 25)));
    renderHistoryList();
  }

  function getActiveSession() {
    let s = state.sessions.find((x) => x.id === state.activeId);
    if (!s) {
      s = { id: "c_" + Date.now(), title: "New chat", messages: [] };
      state.sessions.unshift(s);
      state.activeId = s.id;
    }
    return s;
  }

  function startNewChat() {
    state.activeId = null;
    $("chat-thread").innerHTML = "";
    $("welcome-view").classList.remove("hidden");
    clearAttachment();
    closeSidebar();
    renderHistoryList();
  }

  function loadSession(id) {
    const s = state.sessions.find((x) => x.id === id);
    if (!s) return;
    state.activeId = s.id;
    $("chat-thread").innerHTML = "";
    if (!s.messages.length) {
      $("welcome-view").classList.remove("hidden");
    } else {
      $("welcome-view").classList.add("hidden");
      for (const m of s.messages) {
        if (m.role === "user") {
          appendUserMessage(m.content, m.thumb || null, m.ocr || "");
        } else {
          const ui = appendAIMessage(m.content, m.sources || []);
          attachAIActions(ui.actionsEl, m.content);
        }
      }
    }
    closeSidebar();
    renderHistoryList();
  }

  function renderHistoryList() {
    const el = $("history-list");
    if (!state.sessions.length) {
      el.innerHTML = `<div class="side-meta" style="padding:8px">No chats yet</div>`;
      return;
    }
    el.innerHTML = "";
    for (const s of state.sessions) {
      const btn = document.createElement("button");
      btn.type = "button";
      btn.className = "hist-item" + (s.id === state.activeId ? " active" : "");
      btn.innerHTML = `<span class="hist-title">${escapeHtml(s.title)}</span>`;
      btn.onclick = () => loadSession(s.id);
      el.appendChild(btn);
    }
  }

  // ===== Sidebar Controls =====
  function openSidebar() {
    $("sidebar").classList.add("open");
    $("drawer-backdrop").classList.remove("hidden");
  }
  function closeSidebar() {
    $("sidebar").classList.remove("open");
    $("drawer-backdrop").classList.add("hidden");
  }

  $("btn-open-sidebar").addEventListener("click", () => {
    if (window.innerWidth <= 820) openSidebar();
    else $("sidebar").classList.toggle("hidden");
  });
  $("btn-close-sidebar").addEventListener("click", closeSidebar);
  $("drawer-backdrop").addEventListener("click", closeSidebar);
  $("btn-new-chat").addEventListener("click", startNewChat);
  $("btn-top-new").addEventListener("click", startNewChat);

  document.querySelectorAll(".snav-btn").forEach((btn) => {
    btn.addEventListener("click", () => {
      document.querySelectorAll(".snav-btn").forEach((b) => b.classList.remove("active"));
      document.querySelectorAll(".stab-panel").forEach((p) => p.classList.remove("active"));
      btn.classList.add("active");
      $("stab-" + btn.dataset.stab).classList.add("active");
      if (btn.dataset.stab === "notes" && !$("search-results").innerHTML.trim()) {
        runInstantSearch("GB 50017");
      }
      if (btn.dataset.stab === "files") loadStatusAndDocs();
    });
  });

  // ===== Top Language & Composer Pills =====
  document.querySelectorAll("#ans-lang-group .lseg").forEach((btn) => {
    btn.addEventListener("click", () => {
      state.answerLang = btn.dataset.val;
      localStorage.setItem("steelai_ans_lang", state.answerLang);
      applyLang();
    });
  });

  $("btn-mode-cycle").addEventListener("click", () => {
    state.modeIdx = (state.modeIdx + 1) % MODES.length;
    applyLang();
  });

  $("btn-rag-toggle").addEventListener("click", () => {
    state.useRag = !state.useRag;
    $("btn-rag-toggle").classList.toggle("active", state.useRag);
  });

  // Auto-grow composer textarea + Enter to send on desktop
  const qInput = $("question-input");
  qInput.addEventListener("input", () => {
    qInput.style.height = "auto";
    qInput.style.height = Math.min(140, qInput.scrollHeight) + "px";
  });
  qInput.addEventListener("keydown", (e) => {
    if (e.key === "Enter" && !e.shiftKey && window.innerWidth > 768) {
      e.preventDefault();
      handleSubmit();
    }
  });

  // Starter cards
  document.querySelectorAll(".starter-card").forEach((card) => {
    card.addEventListener("click", () => {
      const act = card.dataset.action;
      if (act === "camera") {
        state.autoTranslateNextPhoto = false;
        $("input-camera").click();
      } else if (act === "translate_photo") {
        state.autoTranslateNextPhoto = true;
        $("input-camera").click();
      } else if (card.dataset.prompt) {
        qInput.value = card.dataset.prompt;
        handleSubmit();
      }
    });
  });

  // ===== Photo Attachment & HTML5 Canvas Preprocessor =====
  function handleImageSelect(file) {
    if (!file) return;
    const reader = new FileReader();
    reader.onload = () => {
      const img = new Image();
      img.onload = async () => {
        state.rawImage = img;
        state.rotation = 0;
        state.cachedOcrText = "";
        $("ocr-text").value = "";
        $("ocr-preview-wrap").classList.add("hidden");
        $("sl-crop-tb").value = "0";
        $("sl-crop-lr").value = "0";
        renderCanvas();
        $("attach-thumb").src = $("preview-canvas").toDataURL("image/jpeg", 0.72);
        $("attach-name").textContent = file.name || "Photo ready";
        $("attach-strip").classList.remove("hidden");

        if (state.autoTranslateNextPhoto) {
          state.autoTranslateNextPhoto = false;
          state.modeIdx = 3; // translate_ru
          applyLang();
          await handleSubmit();
        }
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

    const rot = ((state.rotation % 360) + 360) % 360;
    const swapped = rot === 90 || rot === 270;
    const rawW = swapped ? img.height : img.width;
    const rawH = swapped ? img.width : img.height;
    // 2400px preserves ~205-220 DPI across a full A4 page for crisp small formulas & subscripts
    const scale = Math.min(1, 2400 / Math.max(rawW, rawH));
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

    const cropTB = Number($("sl-crop-tb").value) / 100;
    const cropLR = Number($("sl-crop-lr").value) / 100;
    const sx = Math.round(fullW * cropLR);
    const sy = Math.round(fullH * cropTB);
    const sw = Math.max(40, fullW - sx * 2);
    const sh = Math.max(40, fullH - sy * 2);

    canvas.width = sw;
    canvas.height = sh;
    ctx.drawImage(off, sx, sy, sw, sh, 0, 0, sw, sh);

    const filter = $("filter-mode").value;
    const contrastPct = Number($("sl-contrast").value) / 100;
    if (filter === "doc") {
      // Fast 2D Integral-Image Adaptive Background Normalization for full A4 pages:
      // removes uneven room shadows & lamp glare so every corner of an A4 sheet stays sharp!
      const imgData = ctx.getImageData(0, 0, sw, sh);
      const d = imgData.data;
      const n = sw * sh;
      const gray = new Uint8Array(n);
      const integ = new Float64Array((sw + 1) * (sh + 1));
      for (let y = 0; y < sh; y++) {
        let rowSum = 0;
        const rowOff = y * sw;
        const iOff = (y + 1) * (sw + 1);
        const pOff = y * (sw + 1);
        for (let x = 0; x < sw; x++) {
          const p = (rowOff + x) * 4;
          const g = (0.299 * d[p] + 0.587 * d[p + 1] + 0.114 * d[p + 2]) | 0;
          gray[rowOff + x] = g;
          rowSum += g;
          integ[iOff + x + 1] = integ[pOff + x + 1] + rowSum;
        }
      }
      const r = Math.max(16, Math.round(Math.min(sw, sh) * 0.025));
      for (let y = 0; y < sh; y++) {
        const y1 = Math.max(0, y - r);
        const y2 = Math.min(sh - 1, y + r);
        const rowOff = y * sw;
        for (let x = 0; x < sw; x++) {
          const x1 = Math.max(0, x - r);
          const x2 = Math.min(sw - 1, x + r);
          const area = (x2 - x1 + 1) * (y2 - y1 + 1);
          const sum =
            integ[(y2 + 1) * (sw + 1) + (x2 + 1)] -
            integ[y1 * (sw + 1) + (x2 + 1)] -
            integ[(y2 + 1) * (sw + 1) + x1] +
            integ[y1 * (sw + 1) + x1];
          const localMean = sum / area;
          // Normalize illumination relative to local paper background, preserving crisp text strokes
          let v = localMean > 10 ? (gray[rowOff + x] / localMean) * 238 : gray[rowOff + x];
          v = (v - 185) * (contrastPct * 1.45) + 185;
          v = v > 228 ? 255 : v < 30 ? 0 : Math.max(0, Math.min(255, v));
          const p = (rowOff + x) * 4;
          d[p] = d[p + 1] = d[p + 2] = v;
        }
      }
      ctx.putImageData(imgData, 0, 0);
    } else if (filter !== "orig") {
      const imgData = ctx.getImageData(0, 0, sw, sh);
      const d = imgData.data;
      for (let i = 0; i < d.length; i += 4) {
        let g = 0.299 * d[i] + 0.587 * d[i + 1] + 0.114 * d[i + 2];
        g = (g - 128) * contrastPct + 128;
        if (filter === "contrast") g = Math.max(0, Math.min(255, (g - 128) * 1.25 + 128));
        else g = Math.max(0, Math.min(255, g));
        d[i] = d[i + 1] = d[i + 2] = g;
      }
      ctx.putImageData(imgData, 0, 0);
    }
    state.cachedOcrText = "";
  }

  function clearAttachment() {
    state.rawImage = null;
    state.cachedOcrText = "";
    $("ocr-text").value = "";
    $("ocr-preview-wrap").classList.add("hidden");
    $("attach-strip").classList.add("hidden");
    $("input-camera").value = "";
    $("input-library").value = "";
  }

  $("input-camera").addEventListener("change", (e) => handleImageSelect(e.target.files[0]));
  $("input-library").addEventListener("change", (e) => handleImageSelect(e.target.files[0]));
  $("btn-remove-attach").addEventListener("click", clearAttachment);

  // Modal Photo Editor
  $("btn-open-editor").addEventListener("click", () => {
    renderCanvas();
    $("editor-modal").classList.remove("hidden");
  });
  function closeEditor() {
    if (state.rawImage) $("attach-thumb").src = $("preview-canvas").toDataURL("image/jpeg", 0.72);
    $("editor-modal").classList.add("hidden");
  }
  $("btn-close-editor").addEventListener("click", closeEditor);
  $("btn-editor-done").addEventListener("click", closeEditor);
  $("btn-rot-l").addEventListener("click", () => { state.rotation -= 90; renderCanvas(); });
  $("btn-rot-r").addEventListener("click", () => { state.rotation += 90; renderCanvas(); });
  ["filter-mode", "sl-contrast", "sl-crop-tb", "sl-crop-lr"].forEach((id) => {
    $(id).addEventListener("input", renderCanvas);
  });

  async function runOCROnCanvas() {
    if (!state.rawImage) return "";
    const manualText = $("ocr-text").value.trim();
    if (manualText && state.cachedOcrText) return manualText;

    const dataUrl = $("preview-canvas").toDataURL("image/png");
    const res = await fetch("/api/ocr", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ image_b64: dataUrl, lang: $("ocr-lang").value, psm: 3 }),
    });
    const json = await res.json();
    if (!json.ok) throw new Error(json.error || "OCR failed");
    state.cachedOcrText = json.text || "";
    $("ocr-text").value = state.cachedOcrText;
    return state.cachedOcrText;
  }

  $("btn-ocr-preview").addEventListener("click", async () => {
    $("ocr-preview-wrap").classList.remove("hidden");
    $("ocr-text").value = "Extracting text offline…";
    try {
      await runOCROnCanvas();
    } catch (err) {
      $("ocr-text").value = "OCR error: " + err.message;
    }
  });

  // Quick paperclip upload directly into RAG
  $("input-quick-file").addEventListener("change", async (e) => {
    const file = e.target.files[0];
    if (!file) return;
    $("composer-hint").textContent = `Indexing ${file.name}…`;
    await uploadKnowledgeFile(file);
    e.target.value = "";
  });

  // ===== Smart Non-Fighting Scroll + Stop/Send Toggle =====
  const chatScrollEl = $("chat-scroll");
  chatScrollEl.addEventListener("scroll", () => {
    const distFromBottom = chatScrollEl.scrollHeight - chatScrollEl.scrollTop - chatScrollEl.clientHeight;
    state.userScrolledUp = distFromBottom > 70;
    $("btn-scroll-down").classList.toggle("hidden", !state.userScrolledUp);
  });

  $("btn-scroll-down").addEventListener("click", () => {
    state.userScrolledUp = false;
    $("btn-scroll-down").classList.add("hidden");
    chatScrollEl.scrollTo({ top: chatScrollEl.scrollHeight, behavior: "smooth" });
  });

  function setGeneratingUI(active) {
    state.busy = active;
    const btn = $("btn-send");
    if (active) {
      btn.disabled = false;
      btn.setAttribute("aria-label", "Stop");
      btn.title = "Stop generating";
      btn.innerHTML = `<svg width="14" height="14" viewBox="0 0 24 24" fill="currentColor"><rect x="4" y="4" width="16" height="16" rx="2"/></svg>`;
    } else {
      state.abortCtrl = null;
      btn.disabled = false;
      btn.setAttribute("aria-label", "Send");
      btn.title = "Send";
      btn.innerHTML = `<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M12 19V5"/><path d="m5 12 7-7 7 7"/></svg>`;
    }
  }

  // ===== SSE Streaming & Chat =====
  async function consumeSSE(url, payload, onEvent, signal) {
    const resp = await fetch(url, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload),
      signal,
    });
    if (!resp.ok || !resp.body) throw new Error(`HTTP ${resp.status}`);
    const reader = resp.body.getReader();
    const decoder = new TextDecoder("utf-8");
    let buffer = "";
    while (true) {
      const { value, done } = await reader.read();
      if (done) break;
      buffer += decoder.decode(value, { stream: true });
      const parts = buffer.split("\n\n");
      buffer = parts.pop() || "";
      for (const block of parts) {
        let ev = "message";
        let dataStr = "";
        for (const line of block.split("\n")) {
          if (line.startsWith("event:")) ev = line.slice(6).trim();
          else if (line.startsWith("data:")) dataStr += line.slice(5).trim();
        }
        if (dataStr) {
          try { onEvent(ev, JSON.parse(dataStr)); } catch (_) {}
        }
      }
    }
  }

  function appendUserMessage(text, thumbSrc = null, ocrSnippet = "") {
    $("welcome-view").classList.add("hidden");
    const row = document.createElement("div");
    row.className = "msg-row user";
    const bubble = document.createElement("div");
    bubble.className = "user-bubble";
    if (thumbSrc) {
      const img = document.createElement("img");
      img.src = thumbSrc;
      bubble.appendChild(img);
    }
    const p = document.createElement("div");
    p.textContent = text;
    bubble.appendChild(p);
    if (ocrSnippet) {
      const tag = document.createElement("div");
      tag.className = "ocr-tag";
      tag.textContent = "OCR: " + ocrSnippet.slice(0, 260) + (ocrSnippet.length > 260 ? "…" : "");
      bubble.appendChild(tag);
    }
    row.appendChild(bubble);
    $("chat-thread").appendChild(row);
    scrollBottom();
  }

  function appendAIMessage(initialText = "", sources = []) {
    $("welcome-view").classList.add("hidden");
    const row = document.createElement("div");
    row.className = "msg-row ai";
    row.innerHTML = `
      <div class="ai-block">
        <div class="ai-avatar">S</div>
        <div class="ai-content">
          <div class="msg-body"></div>
          <div class="sources-row hidden"></div>
          <div class="ai-actions hidden"></div>
        </div>
      </div>
    `;
    const bodyEl = row.querySelector(".msg-body");
    const sourcesEl = row.querySelector(".sources-row");
    const actionsEl = row.querySelector(".ai-actions");
    bodyEl.innerHTML = renderMarkdown(initialText);
    if (sources.length) renderSources(sourcesEl, sources);
    $("chat-thread").appendChild(row);
    scrollBottom();
    return { bodyEl, sourcesEl, actionsEl };
  }

  function renderSources(el, sources) {
    if (!sources || !sources.length) return;
    el.classList.remove("hidden");
    el.innerHTML = sources
      .map((s) => `<span class="source-chip">📄 ${escapeHtml((s.heading || s.doc_name).replace(/`/g, ""))}</span>`)
      .join("");
  }

  function attachAIActions(el, rawText) {
    el.innerHTML = "";
    el.classList.remove("hidden");
    const mk = (label, fn) => {
      const b = document.createElement("button");
      b.type = "button";
      b.className = "act-btn";
      b.textContent = label;
      b.onclick = fn;
      return b;
    };
    const copyBtn = mk("Copy", async () => {
      try {
        await navigator.clipboard.writeText(rawText);
        copyBtn.textContent = "Copied ✓";
        setTimeout(() => (copyBtn.textContent = "Copy"), 1200);
      } catch (_) {}
    });
    const ruBtn = mk("🇷🇺 Русский", () => runTranslateInChat(rawText, "ru", "Translate to Russian"));
    const enBtn = mk("🇬🇧 English", () => runTranslateInChat(rawText, "en", "Translate to English"));
    el.append(copyBtn, ruBtn, enBtn);
  }

  async function handleSubmit() {
    if (state.busy) {
      if (state.abortCtrl) state.abortCtrl.abort();
      return;
    }
    const question = qInput.value.trim();
    const hasPhoto = Boolean(state.rawImage);
    if (!question && !hasPhoto) return;

    state.userScrolledUp = false;
    state.abortCtrl = new AbortController();
    setGeneratingUI(true);

    const thumb = hasPhoto ? $("preview-canvas").toDataURL("image/jpeg", 0.65) : null;
    const visionImg = hasPhoto && state.visionReady ? $("preview-canvas").toDataURL("image/jpeg", 0.8) : null;
    const mode = MODES[state.modeIdx].id;

    let ocrText = "";
    if (hasPhoto) {
      $("composer-hint").textContent = "Reading A4 photo with offline OCR…";
      try {
        ocrText = await runOCROnCanvas();
      } catch (err) {
        ocrText = "";
      }
    }

    qInput.value = "";
    qInput.style.height = "auto";
    clearAttachment();

    const displayPrompt =
      question || (mode === "translate_ru" ? "Translate this photo to Russian" : "Solve this problem");

    const session = getActiveSession();
    if (session.messages.length === 0) {
      session.title = displayPrompt.slice(0, 42);
    }
    session.messages.push({ role: "user", content: displayPrompt, thumb, ocr: ocrText });
    appendUserMessage(displayPrompt, thumb, ocrText);

    const aiUI = appendAIMessage("…");
    let fullText = "";
    let usedSources = [];
    let rafPending = false;
    const flushUI = () => {
      rafPending = false;
      aiUI.bodyEl.innerHTML = renderMarkdown(fullText);
      scrollBottom();
    };

    try {
      const historyForLLM = session.messages
        .slice(0, -1)
        .slice(-4)
        .map((m) => ({ role: m.role, content: m.content }));

      const endpoint = mode === "translate_ru" && !question && ocrText ? "/api/translate" : "/api/ask";
      const payload =
        endpoint === "/api/translate"
          ? { text: ocrText, target_lang: "ru" }
          : {
              question,
              ocr_text: ocrText,
              history: historyForLLM,
              answer_lang: state.answerLang,
              task_mode: mode,
              use_rag: state.useRag,
              use_vision: Boolean(visionImg),
              image_b64: visionImg,
            };

      await consumeSSE(
        endpoint,
        payload,
        (ev, data) => {
          if (ev === "sources") {
            usedSources = data.sources || [];
            renderSources(aiUI.sourcesEl, usedSources);
          } else if (ev === "token") {
            fullText += data.text || "";
            if (!rafPending) {
              rafPending = true;
              requestAnimationFrame(flushUI);
            }
          } else if (ev === "error") {
            fullText += `\n\n⚠️ ${data.error || "Error"}`;
            flushUI();
          }
        },
        state.abortCtrl.signal
      );

      flushUI();
      if (fullText.trim()) {
        session.messages.push({ role: "assistant", content: fullText, sources: usedSources });
        attachAIActions(aiUI.actionsEl, fullText);
        saveSessions();
      }
    } catch (err) {
      if (err.name === "AbortError") {
        flushUI();
        if (fullText.trim()) {
          session.messages.push({ role: "assistant", content: fullText, sources: usedSources });
          attachAIActions(aiUI.actionsEl, fullText);
          saveSessions();
        }
      } else {
        aiUI.bodyEl.innerHTML = renderMarkdown("⚠️ " + err.message);
      }
    } finally {
      setGeneratingUI(false);
      $("composer-hint").textContent = "100% Offline • GB 50017 Notes + OCR + Russian/English";
    }
  }

  async function runTranslateInChat(text, targetLang, label) {
    if (state.busy) return;
    state.userScrolledUp = false;
    state.abortCtrl = new AbortController();
    setGeneratingUI(true);

    const session = getActiveSession();
    session.messages.push({ role: "user", content: label });
    appendUserMessage(label);
    const aiUI = appendAIMessage("…");
    let fullText = "";
    let rafPending = false;
    const flushUI = () => {
      rafPending = false;
      aiUI.bodyEl.innerHTML = renderMarkdown(fullText);
      scrollBottom();
    };

    try {
      await consumeSSE(
        "/api/translate",
        { text, target_lang: targetLang },
        (ev, data) => {
          if (ev === "token") {
            fullText += data.text || "";
            if (!rafPending) {
              rafPending = true;
              requestAnimationFrame(flushUI);
            }
          }
        },
        state.abortCtrl.signal
      );
      flushUI();
      if (fullText.trim()) {
        session.messages.push({ role: "assistant", content: fullText, sources: [] });
        attachAIActions(aiUI.actionsEl, fullText);
        saveSessions();
      }
    } catch (err) {
      if (err.name !== "AbortError") {
        aiUI.bodyEl.innerHTML = renderMarkdown("⚠️ " + err.message);
      }
    } finally {
      setGeneratingUI(false);
    }
  }

  $("ask-form").addEventListener("submit", (e) => {
    e.preventDefault();
    handleSubmit();
  });

  // ===== Sidebar Instant Notes Search =====
  async function runInstantSearch(q) {
    const query = (q || "").trim();
    if (!query) return;
    $("instant-search-input").value = query;
    const box = $("search-results");
    box.innerHTML = `<div class="side-meta">Searching…</div>`;
    try {
      const r = await fetch(`/api/knowledge/search?q=${encodeURIComponent(query)}&limit=6`);
      const json = await r.json();
      const hits = json.results || [];
      box.innerHTML = hits.length ? "" : `<div class="side-meta">No matches</div>`;
      for (const h of hits) {
        const card = document.createElement("div");
        card.className = "side-res-card";
        card.innerHTML = `
          <div class="side-res-title">${escapeHtml(h.heading || h.doc_name)}</div>
          <div class="side-res-body">${escapeHtml(h.content)}</div>
          <div class="side-res-acts"></div>
        `;
        const acts = card.querySelector(".side-res-acts");
        const askB = document.createElement("button");
        askB.className = "mini-pill";
        askB.textContent = "Ask AI";
        askB.onclick = () => {
          closeSidebar();
          qInput.value = `Explain "${h.heading}" step-by-step.`;
          handleSubmit();
        };
        const trB = document.createElement("button");
        trB.className = "mini-pill";
        trB.textContent = "→ RU";
        trB.onclick = () => {
          closeSidebar();
          runTranslateInChat(h.content, "ru", `Translate: ${h.heading}`);
        };
        acts.append(askB, trB);
        box.appendChild(card);
      }
    } catch (err) {
      box.innerHTML = `<div class="side-meta">Error: ${escapeHtml(err.message)}</div>`;
    }
  }

  $("instant-search-input").addEventListener("keydown", (e) => {
    if (e.key === "Enter") {
      e.preventDefault();
      runInstantSearch($("instant-search-input").value);
    }
  });
  document.querySelectorAll(".qchip").forEach((b) => {
    b.addEventListener("click", () => runInstantSearch(b.dataset.q));
  });

  // ===== Knowledge Base Upload & Status =====
  async function uploadKnowledgeFile(file) {
    try {
      const b64 = await new Promise((res, rej) => {
        const r = new FileReader();
        r.onload = () => res(r.result);
        r.onerror = () => rej(new Error("Read error"));
        r.readAsDataURL(file);
      });
      const resp = await fetch("/api/knowledge/upload", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ filename: file.name, content_b64: b64 }),
      });
      const json = await resp.json();
      const msg = json.ok ? `Added ${file.name} (${json.stats.chunks} chunks)` : `Error: ${json.error}`;
      $("upload-status").textContent = msg;
      $("composer-hint").textContent = msg;
      loadStatusAndDocs();
    } catch (err) {
      $("upload-status").textContent = "Upload failed: " + err.message;
    }
  }

  $("input-upload").addEventListener("change", async (e) => {
    for (const f of Array.from(e.target.files || [])) await uploadKnowledgeFile(f);
    e.target.value = "";
  });

  $("btn-reindex").addEventListener("click", async () => {
    $("upload-status").textContent = "Refreshing index…";
    await fetch("/api/knowledge/reindex", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ force: false }),
    });
    $("upload-status").textContent = "Index updated";
    loadStatusAndDocs();
  });

  $("chk-iphone-dirs").addEventListener("change", async () => {
    await fetch("/api/knowledge/toggle_iphone_dirs", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ enabled: $("chk-iphone-dirs").checked }),
    });
    loadStatusAndDocs();
  });

  async function loadStatusAndDocs() {
    try {
      const [stR, kbR] = await Promise.all([fetch("/api/status"), fetch("/api/knowledge")]);
      const st = await stR.json();
      const kb = await kbR.json();

      const llm = st.llm || {};
      const mem = st.memory || {};
      const rag = st.rag || {};
      const ocr = st.ocr || {};

      state.visionReady = Boolean(llm.vision_ready);
      $("status-dot").classList.toggle("online", Boolean(llm.online));
      $("model-sub").textContent = llm.online ? llm.profile || "Local LLM" : "RAG + OCR";
      $("sys-footer").textContent =
        `${llm.online ? "LLM Online" : "LLM Offline"} • ${rag.chunks || 0} chunks • ` +
        `${mem.available_mb || "?"}/${mem.total_mb || "?"} MB RAM • OCR: ${(ocr.languages || []).join("+") || "none"}`;

      $("chk-iphone-dirs").checked = Boolean(rag.index_iphone_dirs);

      const docs = kb.documents || [];
      $("doc-list").innerHTML = "";
      for (const d of docs) {
        const row = document.createElement("div");
        row.className = "side-doc";
        row.innerHTML = `<span class="side-doc-name" title="${escapeHtml(d.name)}">${escapeHtml(d.name)}</span><span class="side-meta">${d.chunk_count}c</span>`;
        if (d.source_group === "uploaded") {
          const del = document.createElement("button");
          del.className = "text-btn";
          del.textContent = "✕";
          del.onclick = async () => {
            await fetch(`/api/knowledge/doc?id=${d.id}`, { method: "DELETE" });
            loadStatusAndDocs();
          };
          row.appendChild(del);
        }
        $("doc-list").appendChild(row);
      }

      const pdfs = st.bundled_pdfs || [];
      $("pdf-list").innerHTML = pdfs
        .map(
          (p) =>
            `<div class="side-doc"><span class="side-doc-name">${escapeHtml(p.name)}</span><a href="${p.url}" target="_blank">Open</a></div>`
        )
        .join("");
    } catch (_) {}
  }

  // ===== Helpers =====
  function scrollBottom(force = false) {
    if (!force && state.userScrolledUp) return;
    chatScrollEl.scrollTop = chatScrollEl.scrollHeight;
  }

  function escapeHtml(s) {
    return String(s || "")
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  // Convert raw LaTeX expressions into clean, human-readable Unicode engineering math
  function prettyMath(raw) {
    let s = String(raw || "");
    // Fractions & roots (nested up to 2 levels)
    for (let k = 0; k < 2; k++) {
      s = s.replace(/\\frac\s*\{([^{}]+)\}\s*\{([^{}]+)\}/g, "($1) / ($2)");
      s = s.replace(/\\sqrt\s*\{([^{}]+)\}/g, "√($1)");
      s = s.replace(/\\text\s*\{([^{}]+)\}/g, "$1");
      s = s.replace(/\\mathrm\s*\{([^{}]+)\}/g, "$1");
    }
    const map = [
      [/\\times/g, "×"],
      [/\\cdot/g, "·"],
      [/\\pm/g, "±"],
      [/\\le(?:q)?/g, "≤"],
      [/\\ge(?:q)?/g, "≥"],
      [/\\neq/g, "≠"],
      [/\\approx/g, "≈"],
      [/\\sigma/g, "σ"],
      [/\\tau/g, "τ"],
      [/\\varphi|\\phi/g, "φ"],
      [/\\lambda/g, "λ"],
      [/\\gamma/g, "γ"],
      [/\\beta/g, "β"],
      [/\\alpha/g, "α"],
      [/\\eta/g, "η"],
      [/\\mu/g, "μ"],
      [/\\varepsilon|\\epsilon/g, "ε"],
      [/\\pi/g, "π"],
      [/\\Delta/g, "Δ"],
      [/\\Sigma|\\sum/g, "Σ"],
      [/\\left|\\right/g, ""],
      [/\\,|\\;|\\:|\\!/g, " "],
      [/\^2\b/g, "²"],
      [/\^3\b/g, "³"],
      [/\^4\b/g, "⁴"],
      [/\^6\b/g, "⁶"],
      [/\^\{2\}/g, "²"],
      [/\^\{3\}/g, "³"],
      [/\^\{4\}/g, "⁴"],
      [/\^\{6\}/g, "⁶"],
      [/\{([A-Za-z0-9_]+)\}/g, "$1"],
    ];
    for (const [re, rep] of map) s = s.replace(re, rep);
    return s.replace(/\s{2,}/g, " ").trim();
  }

  function renderMarkdown(md) {
    // 1. Pre-convert multi-line display math blocks (\[ ... \] and $$ ... $$) into placeholder tokens
    const mathBlocks = [];
    let normalized = String(md || "").replace(/\\\[([\s\S]*?)\\\]|\$\$([\s\S]*?)\$\$/g, (_, a, b) => {
      const idx = mathBlocks.length;
      mathBlocks.push(prettyMath(a !== undefined ? a : b));
      return `\n@@MATHBLOCK_${idx}@@\n`;
    });

    const lines = escapeHtml(normalized).split("\n");
    let html = "";
    let inList = false;
    let i = 0;

    const inline = (t) =>
      t
        .replace(/\\\(([\s\S]*?)\\\)/g, (_, m) => `<span class="math-inline">${prettyMath(m)}</span>`)
        .replace(/\$([^$\n]+)\$/g, (_, m) => `<span class="math-inline">${prettyMath(m)}</span>`)
        .replace(/`([^`]+)`/g, "<code>$1</code>")
        .replace(/\*\*([^*]+)\*\*/g, "<strong>$1</strong>")
        .replace(/_([^_]+)_/g, "<em>$1</em>");

    const closeList = () => {
      if (inList) {
        html += "</ul>";
        inList = false;
      }
    };

    while (i < lines.length) {
      const line = lines[i].trimEnd();
      const trimmed = line.trim();

      const mb = /^@@MATHBLOCK_(\d+)@@$/.exec(trimmed);
      if (mb) {
        closeList();
        html += `<div class="math-block">${escapeHtml(mathBlocks[Number(mb[1])] || "")}</div>`;
        i++;
        continue;
      }

      // Markdown table block
      if (
        trimmed.startsWith("|") &&
        trimmed.endsWith("|") &&
        i + 1 < lines.length &&
        /^\|[\s:|-]+\|$/.test(lines[i + 1].trim())
      ) {
        closeList();
        const parseRow = (r) =>
          r
            .trim()
            .slice(1, -1)
            .split("|")
            .map((c) => inline(c.trim()));
        const headers = parseRow(trimmed);
        i += 2;
        const rows = [];
        while (i < lines.length && lines[i].trim().startsWith("|") && lines[i].trim().endsWith("|")) {
          rows.push(parseRow(lines[i].trim()));
          i++;
        }
        html += `<div class="table-wrap"><table><thead><tr>${headers.map((h) => `<th>${h}</th>`).join("")}</tr></thead><tbody>`;
        for (const r of rows) {
          html += `<tr>${r.map((c) => `<td>${c}</td>`).join("")}</tr>`;
        }
        html += `</tbody></table></div>`;
        continue;
      }

      if (/^#{1,4}\s+/.test(trimmed)) {
        closeList();
        html += `<p><strong>${inline(trimmed.replace(/^#{1,4}\s+/, ""))}</strong></p>`;
      } else if (/^[-*•]\s+/.test(trimmed)) {
        if (!inList) {
          html += "<ul>";
          inList = true;
        }
        html += `<li>${inline(trimmed.replace(/^[-*•]\s+/, ""))}</li>`;
      } else if (!trimmed) {
        closeList();
      } else {
        closeList();
        html += `<p>${inline(trimmed)}</p>`;
      }
      i++;
    }
    closeList();
    return html || "<p></p>";
  }

  // Init
  applyLang();
  renderHistoryList();
  loadStatusAndDocs();
  setInterval(loadStatusAndDocs, 20000);
})();
