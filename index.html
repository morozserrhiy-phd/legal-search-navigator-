<!DOCTYPE html>
<html lang="uk">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Цифровий маршрут правового пошуку та верифікації — ІПП № 20 (v2.0)</title>
  <style>
    :root {
      --navy: #0f2544; --blue: #1d4ed8; --blue-soft: #eff6ff;
      --green: #15803d; --green-soft: #f0fdf4;
      --red: #dc2626; --red-soft: #fef2f2;
      --amber: #b45309; --amber-soft: #fef3c7;
      --slate-900: #0f172a; --slate-700: #334155; --slate-500: #64748b;
      --slate-200: #e2e8f0; --bg: #f8fafc; --white: #ffffff;
    }
    * { box-sizing: border-box; }
    body { margin: 0; font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; background: var(--bg); color: var(--slate-900); line-height: 1.5; }
    header { background: var(--navy); color: var(--white); padding: 16px 16px 0; }
    .head-wrap { max-width: 1080px; margin: 0 auto; }
    .head-top { display: flex; justify-content: space-between; align-items: flex-start; gap: 12px; flex-wrap: wrap; padding-bottom: 12px; }
    h1 { margin: 0; font-size: 20px; line-height: 1.25; }
    .subtitle { font-size: 12px; color: #cbd5e1; margin-top: 4px; }
    .status-bar { display: flex; align-items: center; gap: 8px; flex-wrap: wrap; }
    .badge { font-size: 12px; font-weight: 600; padding: 4px 10px; border-radius: 999px; background: rgba(255,255,255,0.14); color: #fff; }
    .tabs { display: flex; gap: 6px; overflow-x: auto; padding-bottom: 2px; }
    .tab-btn { background: transparent; border: none; color: #cbd5e1; padding: 10px 14px; font-size: 13px; font-weight: 600; cursor: pointer; border-bottom: 3px solid transparent; white-space: nowrap; }
    .tab-btn.active { color: #fff; border-bottom-color: #f59e0b; background: rgba(255,255,255,0.08); border-radius: 8px 8px 0 0; }
    main { max-width: 1080px; margin: 16px auto 40px; padding: 0 12px; }
    .panel { display: none; }
    .panel.active { display: block; }
    .card { background: var(--white); border: 1px solid var(--slate-200); border-radius: 12px; padding: 16px; margin-bottom: 14px; box-shadow: 0 1px 2px rgba(15,23,42,0.04); }
    .card-head { display: flex; justify-content: space-between; align-items: center; gap: 8px; flex-wrap: wrap; margin-bottom: 12px; font-weight: 700; font-size: 15px; color: var(--navy); }
    .pill { font-size: 12px; font-weight: 600; padding: 3px 10px; border-radius: 999px; background: var(--blue-soft); color: var(--blue); }
    .pill.amber { background: var(--amber-soft); color: var(--amber); }
    .grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(220px, 1fr)); gap: 10px; }
    .field { display: flex; flex-direction: column; gap: 4px; }
    label { font-size: 12px; font-weight: 600; color: var(--slate-700); }
    input, select, textarea { width: 100%; padding: 9px 11px; border: 1px solid #cbd5e1; border-radius: 8px; font-size: 14px; font-family: inherit; background: #fff; }
    input:focus, select:focus, textarea:focus { outline: none; border-color: var(--blue); box-shadow: 0 0 0 3px rgba(29,78,216,0.12); }
    .btn-row { display: flex; flex-wrap: wrap; gap: 8px; margin-top: 10px; }
    .btn { padding: 8px 13px; border-radius: 8px; border: 1px solid #cbd5e1; background: #fff; color: var(--slate-900); font-size: 13px; font-weight: 600; cursor: pointer; text-decoration: none; display: inline-flex; align-items: center; gap: 5px; }
    .btn.primary { background: var(--blue); border-color: var(--blue); color: #fff; }
    .btn.danger { background: var(--red); border-color: var(--red); color: #fff; }
    .btn.sm { padding: 5px 10px; font-size: 12px; }
    .chips { display: flex; flex-wrap: wrap; gap: 6px; margin-top: 8px; }
    .chip { background: var(--blue-soft); color: var(--blue); border: 1px solid #bfdbfe; border-radius: 999px; padding: 4px 10px; font-size: 12px; cursor: pointer; }
    .chip:hover { background: #dbeafe; }
    .res-box { border: 1px solid var(--slate-200); border-radius: 10px; padding: 11px 12px; margin-bottom: 8px; background: #fff; }
    .res-ok { background: var(--green-soft); border-left: 4px solid var(--green); }
    .res-warn { background: var(--red-soft); border-left: 4px solid var(--red); }
    .res-info { background: var(--blue-soft); border-left: 4px solid var(--blue); }
    .tags { display: flex; flex-wrap: wrap; gap: 5px; margin: 5px 0; }
    .tag { font-size: 11px; font-weight: 600; padding: 2px 8px; border-radius: 999px; background: #e2e8f0; color: #1e293b; }
    .tag.just { background: #e0e7ff; color: #3730a3; }
    .tag.cat { background: var(--amber-soft); color: #92400e; }
    .step-item { border: 1px solid var(--slate-200); border-radius: 10px; padding: 10px 12px; margin-bottom: 8px; }
    .step-item h4 { margin: 0 0 6px; font-size: 14px; color: var(--navy); }
    .check-row { display: flex; align-items: flex-start; gap: 8px; margin: 6px 0; font-size: 13px; cursor: pointer; }
    .check-row input { width: auto; margin-top: 3px; }
    table { width: 100%; border-collapse: collapse; font-size: 13px; }
    th, td { border-bottom: 1px solid var(--slate-200); padding: 8px 6px; text-align: left; vertical-align: top; }
    th { background: #f1f5f9; color: var(--slate-700); font-size: 12px; }
    .toggles { display: grid; grid-template-columns: repeat(auto-fit, minmax(220px, 1fr)); gap: 8px; }
    .toggle-box { display: flex; gap: 8px; align-items: flex-start; border: 1px solid var(--slate-200); border-radius: 8px; padding: 9px; font-size: 13px; cursor: pointer; }
    .toggle-box input { width: auto; margin-top: 3px; }
    .toast { position: fixed; bottom: 16px; right: 16px; background: var(--navy); color: #fff; padding: 10px 14px; border-radius: 8px; font-size: 13px; display: none; z-index: 99; }
    @media print {
      header, .no-print { display: none !important; }
      .panel { display: block !important; }
      body { background: #fff; }
      .card { box-shadow: none; border: 1px solid #cbd5e1; break-inside: avoid; }
    }
  </style>
</head>
<body>
  <header>
    <div class="head-wrap">
      <div class="head-top">
        <div>
          <h1>Цифровий маршрут правового пошуку та верифікації</h1>
          <div class="subtitle">ІПП № 20 (v2.0) • Спеціальність D8 «Право» • Кафедра ІТ та кібербезпеки НАВС</div>
        </div>
        <div class="status-bar">
          <span class="badge" id="progressText">0 / 14 пунктів (0%)</span>
          <span class="badge" id="statusBadge">Чернетка</span>
        </div>
      </div>
      <nav class="tabs">
        <button class="tab-btn active" data-tab="route">1. Пошук і маршрут</button>
        <button class="tab-btn" data-tab="tracker">2. База ВС, ШІ-аудит і трекер (<span id="trackerCount">0</span>)</button>
        <button class="tab-btn" data-tab="guide">3. Покрокова інструкція</button>
      </nav>
    </div>
  </header>

  <main>
    <section class="panel active" id="panel-route">
      <div class="card" style="border-left: 4px solid var(--blue);">
        <div class="card-head">
          <span>Швидкий пошук за вашим юридичним питанням</span>
          <span class="pill">Прямі переходи + база ВС</span>
        </div>
        <div class="field">
          <label for="quickQuery">Введіть тему спору або ключові слова (напр.: кредит, земельні, аліменти, пеня воєнний стан)</label>
          <input id="quickQuery" type="text" placeholder="Введіть суть питання або ключові слова..." />
        </div>
        <div class="btn-row">
          <button class="btn primary" id="btnQuickSC" type="button">Шукати в постановах ВС →</button>
          <button class="btn" id="btnQuickRada" type="button">Закони на zakon.rada.gov.ua ↗</button>
          <button class="btn" id="btnQuickSupreme" type="button">Позиції на supreme.court.gov.ua ↗</button>
          <button class="btn" id="btnQuickEdrsr" type="button">Повний ЄДРСР (Google-фільтр) ↗</button>
          <button class="btn" id="btnQuickHudoc" type="button">Практика ЄСПЛ (HUDOC) ↗</button>
        </div>
      </div>

      <div class="card">
        <div class="card-head">
          <span>Паспорт кейсу (анонімізований)</span>
          <button class="btn sm no-print" id="btnLoadDemo" type="button">Завантажити приклад кейсу</button>
        </div>
        <div class="grid">
          <div class="field"><label for="caseCode">Умовний код кейсу (без ПІБ)</label><input id="caseCode" placeholder="CASE-2026-01" /></div>
          <div class="field">
            <label for="caseBranch">Галузь права</label>
            <select id="caseBranch">
              <option>Цивільне / договірне право</option>
              <option>Адміністративне право</option>
              <option>Господарське право</option>
              <option>Сімейне / трудове право</option>
              <option>Земельне / аграрне право</option>
              <option>Кримінальний процес</option>
            </select>
          </div>
          <div class="field"><label for="caseDate">Дата виникнення правовідносин</label><input id="caseDate" type="date" /></div>
          <div class="field"><label for="caseDisputeDate">Дата порушення / звернення</label><input id="caseDisputeDate" type="date" /></div>
        </div>
        <div class="toggles" style="margin-top:10px;">
          <label class="toggle-box"><input type="checkbox" id="flagAI" /><span><strong>Залучався ШІ</strong> — обов'язково проженіть текст через ШІ-аудит на 2-й вкладці</span></label>
          <label class="toggle-box"><input type="checkbox" id="flagMartial" /><span><strong>Воєнний стан</strong> — перевірте спецстроки та Закон № 389-VIII / № 4434-IX</span></label>
          <label class="toggle-box"><input type="checkbox" id="flagEchr" /><span><strong>ЄСПЛ / право ЄС</strong> — перевірте HUDOC та Угоду про асоціацію</span></label>
        </div>
      </div>

      <div class="card">
        <div class="card-head">
          <span>Контрольний маршрут верифікації (7 кроків)</span>
          <button class="btn sm no-print" id="btnResetChecks" type="button">Скинути позначки</button>
        </div>
        <div id="stepsContainer"></div>
      </div>
    </section>

    <section class="panel" id="panel-tracker">
      <div class="card">
        <div class="card-head">
          <span>Пошук постанов Верховного Суду (за номером, категорією спору або суддею)</span>
          <span class="pill" id="indexBadge">База індексу: завантаження...</span>
        </div>
        <div class="grid">
          <div class="field">
            <label for="edrsrQuery">Номер справи, категорія спору, суддя або ID ЄДРСР</label>
            <input id="edrsrQuery" type="text" placeholder="Напр.: 903/602/24, кредит, земельн, алімент" />
          </div>
          <div class="field">
            <label for="justiceFilter">Вид судочинства</label>
            <select id="justiceFilter">
              <option value="">Усі види судочинства</option>
              <option value="цивільн">Цивільне судочинство</option>
              <option value="адміністративн">Адміністративне судочинство</option>
              <option value="господарськ">Господарське судочинство</option>
              <option value="кримінальн">Кримінальне судочинство</option>
            </select>
          </div>
        </div>
        <div class="chips" id="topicChips">
          <button type="button" class="chip" data-q="позовн">позовна давність</button>
          <button type="button" class="chip" data-q="кредит">кредит / позика</button>
          <button type="button" class="chip" data-q="земельн">земельні спори</button>
          <button type="button" class="chip" data-q="алімент">аліменти / сімейні</button>
          <button type="button" class="chip" data-q="податк">податкові спори</button>
          <button type="button" class="chip" data-q="пенсійн">пенсійні спори</button>
          <button type="button" class="chip" data-q="догов">договірні спори</button>
          <button type="button" class="chip" data-q="відшкодув">відшкодування шкоди</button>
        </div>
        <div class="btn-row">
          <button class="btn primary" id="btnSearchSC" type="button">Шукати в базі ВС</button>
          <button class="btn" id="btnOpenById" type="button">Відкрити в ЄДРСР за ID ↗</button>
          <a class="btn" href="https://reyestr.court.gov.ua/" target="_blank" rel="noopener noreferrer">Повний ЄДРСР ↗</a>
        </div>
        <div id="searchResults" style="margin-top:10px;"></div>
      </div>

      <div class="card" style="border-left: 4px solid var(--amber);">
        <div class="card-head">
          <span>Автоматична перевірка тексту від ШІ на галюцинації</span>
          <span class="pill amber">Антифейк-контроль</span>
        </div>
        <div class="field">
          <label for="aiText">Вставте відповідь ChatGPT / Gemini з номерами справ або посиланнями на ЄДРСР:</label>
          <textarea id="aiText" rows="4" placeholder="Вставте абзац від ШІ з номерами справ на кшталт 903/602/24 або 755/99999/26..."></textarea>
        </div>
        <div class="btn-row">
          <button class="btn primary" id="btnAuditAI" type="button">Перевірити всі справи в тексті</button>
          <button class="btn" id="btnDemoAI" type="button">Тестовий текст із галюцинацією</button>
          <button class="btn" id="btnClearAI" type="button">Очистити</button>
        </div>
        <div id="aiAuditResults" style="margin-top:10px;"></div>
      </div>

      <div class="card">
        <div class="card-head"><span>Додати норму закону або джерело вручну</span></div>
        <form id="addSourceForm" class="grid">
          <div class="field"><label for="srcTitle">Закон / стаття / джерело *</label><input id="srcTitle" required placeholder="Напр.: ЦК України, ст. 257, 261" /></div>
          <div class="field">
            <label for="srcLevel">Рівень достовірності</label>
            <select id="srcLevel">
              <option value="1">Рівень 1 — Офіційне першоджерело (Рада / ЄДРСР / ВС)</option>
              <option value="2">Рівень 2 — Офіційні роз'яснення / Мін'юст / Омбудсман</option>
              <option value="3">Рівень 3 — Наукова доктрина / коментар</option>
              <option value="4">Рівень 4 — ШІ / статті (потребує перевірки!)</option>
            </select>
          </div>
          <div class="field"><label for="srcUrl">Посилання</label><input id="srcUrl" placeholder="https://zakon.rada.gov.ua/..." /></div>
          <div class="field"><label for="srcNote">Короткий висновок</label><input id="srcNote" placeholder="Редакція чинна на дату спору" /></div>
          <div class="field" style="justify-content:flex-end;"><button class="btn primary" type="submit">+ Додати в протокол</button></div>
        </form>
      </div>

      <div class="card">
        <div class="card-head">
          <span>Протокол верифікації (перевірені джерела)</span>
          <div class="btn-row no-print" style="margin-top:0;">
            <button class="btn sm" id="btnCopyReport" type="button">Копіювати звіт</button>
            <button class="btn sm primary" id="btnPrint" type="button">Друк / PDF</button>
            <button class="btn sm" id="btnExportJson" type="button">Експорт JSON</button>
            <button class="btn sm danger" id="btnClearTracker" type="button">Очистити</button>
          </div>
        </div>
        <div style="overflow-x:auto;">
          <table>
            <thead><tr><th>Джерело</th><th>Рівень</th><th>Дата перевірки</th><th>Нотатка</th><th class="no-print">Дія</th></tr></thead>
            <tbody id="trackerBody"></tbody>
          </table>
        </div>
      </div>
    </section>

    <section class="panel" id="panel-guide">
      <div class="card">
        <div class="card-head"><span>Як користуватися навігатором за 3 хвилини</span></div>
        <p><strong>➔ Крок 1.</strong> На 1-й вкладці введіть тему спору (наприклад, <code>кредит</code> або <code>земельні</code>) і натисніть <strong>«Шукати в постановах ВС →»</strong> або відкрийте закони на <code>zakon.rada.gov.ua</code>.</p>
        <p><strong>➔ Крок 2.</strong> На 2-й вкладці перегляньте свіжі постанови Верховного Суду за вашою категорією спору, натисніть <strong>«Відкрити в ЄДРСР ↗»</strong> для перевірки тексту очима, а потім <strong>«+ У трекер»</strong>.</p>
        <p><strong>➔ Крок 3.</strong> Якщо користувалися ChatGPT/Gemini — вставте його текст у блок <strong>«Автоматична перевірка тексту від ШІ на галюцинації»</strong>. Зеленим підсвітить реальні справи, червоним — ті, що треба перевірити вручну через ризик вигадки.</p>
        <p><strong>➔ Крок 4.</strong> Унизу 2-ї вкладки натисніть <strong>«Копіювати звіт»</strong> або <strong>«Друк / PDF»</strong> — отримаєте готовий протокол верифікації з датами й прямими посиланнями на першоджерела.</p>
      </div>
    </section>
  </main>

  <div class="toast" id="toast"></div>

  <script>
    (function () {
      const STORAGE_KEY = "ipp20_navigator_v2";
      const STEPS = [
        { title: "1. Кваліфікація питання та ключові факти", items: ["Анонімізовано персональні дані клієнта (Закон № 2297-VI)", "Зафіксовано дату виникнення правовідносин і дату порушення права"] },
        { title: "2. Первинна перевірка і фільтр ШІ", items: ["Усі номери справ із ШІ прогнано через ШІ-аудит або ЄДРСР", "Відкинуто вторинні сайти без посилання на першоджерело"] },
        { title: "3. Чинна норма права (zakon.rada.gov.ua)", items: ["Перевірено редакцію кодексу/закону саме на дату правовідносин", "Перевірено підзаконні акти та норми воєнного стану (за потреби)"] },
        { title: "4. Судова практика Верховного Суду (ЄДРСР)", items: ["Перевірено актуальні постанови ВС та ВП ВС за подібних обставин", "Текст рішення прочитано в ЄДРСР, а не лише за заголовком"] },
        { title: "5. Міжнародні стандарти (за наявності елемента)", items: ["Звірено релевантну практику ЄСПЛ (HUDOC) або акти ЄС"] },
        { title: "6. Перевірка колізій та ризиків", items: ["Виявлено можливі розбіжності у практиці та альтернативні тлумачення", "Зафіксовано межі відповідальності та потребу ескалації керівнику"] },
        { title: "7. Протокол верифікації", items: ["Усі ключові норми й рішення додано в трекер із посиланнями", "Сформовано підсумковий звіт (PDF / копіювання / JSON)"] }
      ];

      let edrsrIndex = [
        {
          doc_id: "128845028", cause_num: "903/602/24", court: "Велика Палата Верховного Суду",
          date: "2025-07-02", type: "Постанова", justice: "Господарське",
          category: "Спори щодо позовної давності та ст. 625 ЦК України", judge: "Велика Палата ВС",
          url: "https://reyestr.court.gov.ua/Review/128845028"
        },
        {
          doc_id: "132640000", cause_num: "922/3456/23", court: "ОП КГС Верховного Суду",
          date: "2025-12-19", type: "Постанова", justice: "Господарське",
          category: "Застосування Прикінцевих положень ЦК України щодо позовної давності", judge: "ОП КГС ВС",
          url: "https://supreme.court.gov.ua/supreme/pro_sud/rishennya_obedn_palati_kgs_vs/2025_12_19_922_3456_23"
        }
      ];

      let state = { caseCode: "", caseBranch: "Цивільне / договірне право", caseDate: "", caseDisputeDate: "", flags: {}, checks: {}, sources: [] };

      const esc = (s) => String(s || "").replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", "\"": "&quot;", "'": "&#39;" }[c]));
      const toast = (msg) => { const t = document.getElementById("toast"); t.textContent = msg; t.style.display = "block"; setTimeout(() => { t.style.display = "none"; }, 2200); };
      const save = () => { try { localStorage.setItem(STORAGE_KEY, JSON.stringify(state)); } catch (e) {} };
      const load = () => { try { const raw = localStorage.getItem(STORAGE_KEY); if (raw) state = Object.assign(state, JSON.parse(raw)); } catch (e) {} };

      function switchTab(name) {
        document.querySelectorAll(".tab-btn").forEach((b) => b.classList.toggle("active", b.dataset.tab === name));
        document.querySelectorAll(".panel").forEach((p) => p.classList.toggle("active", p.id === "panel-" + name));
      }

      function renderProgress() {
        const total = STEPS.reduce((a, s) => a + s.items.length, 0);
        const done = Object.values(state.checks).filter(Boolean).length;
        const pct = Math.round((done / total) * 100);
        document.getElementById("progressText").textContent = `${done} / ${total} пунктів (${pct}%)`;
        document.getElementById("statusBadge").textContent = done === 0 ? "Чернетка" : (done === total ? "Верифіковано" : "У роботі");
        document.getElementById("trackerCount").textContent = String(state.sources.length);
      }

      function renderSteps() {
        const wrap = document.getElementById("stepsContainer");
        wrap.innerHTML = STEPS.map((st, si) => `
          <div class="step-item">
            <h4>${esc(st.title)}</h4>
            ${st.items.map((txt, ii) => {
              const id = `s${si}_${ii}`;
              return `<label class="check-row"><input type="checkbox" data-cid="${id}" ${state.checks[id] ? "checked" : ""}/><span>${esc(txt)}</span></label>`;
            }).join("")}
          </div>
        `).join("");
        wrap.querySelectorAll("input[data-cid]").forEach((cb) => {
          cb.addEventListener("change", () => { state.checks[cb.dataset.cid] = cb.checked; save(); renderProgress(); });
        });
      }

      function renderTracker() {
        const tb = document.getElementById("trackerBody");
        if (!state.sources.length) {
          tb.innerHTML = `<tr><td colspan="5" style="color:var(--slate-500);">Поки що немає доданих джерел. Знайдіть постанову ВС вище та натисніть «+ У трекер» або додайте закон вручну.</td></tr>`;
          renderProgress();
          return;
        }
        tb.innerHTML = state.sources.map((s, idx) => `
          <tr>
            <td><strong>${esc(s.title)}</strong>${s.url ? `<br><a href="${esc(s.url)}" target="_blank" rel="noopener noreferrer">Відкрити джерело ↗</a>` : ""}</td>
            <td>Рівень ${esc(s.level || "1")}</td>
            <td>${esc(s.checkedAt || "")}</td>
            <td>${esc(s.note || "")}</td>
            <td class="no-print"><button class="btn sm" data-del="${idx}" type="button">✕</button></td>
          </tr>
        `).join("");
        tb.querySelectorAll("button[data-del]").forEach((b) => {
          b.addEventListener("click", () => { state.sources.splice(Number(b.dataset.del), 1); save(); renderTracker(); });
        });
        renderProgress();
      }

      function addRecordToTracker(m, tag) {
        const parts = [m.justice, m.category, m.judge ? ("Суддя: " + m.judge) : ""].filter(Boolean);
        state.sources.push({
          title: `${m.type || "Постанова"} (${m.court || "ВС"}) від ${m.date || "—"} у справі № ${m.cause_num || m.doc_id}`,
          level: "1",
          checkedAt: new Date().toISOString().slice(0, 10),
          url: m.url || `https://reyestr.court.gov.ua/Review/${m.doc_id}`,
          note: parts.join(" • ") || tag
        });
        save();
        renderTracker();
        toast("Додано до протоколу");
      }

      function renderSearch() {
        const q = (document.getElementById("edrsrQuery").value || "").trim();
        const jFilter = (document.getElementById("justiceFilter").value || "").trim().toLowerCase();
        const box = document.getElementById("searchResults");
        if (!q && !jFilter) {
          box.innerHTML = `<div class="res-box res-info">Введіть номер справи (напр. <code>903/602/24</code>), ключове слово теми (напр. <code>кредит</code>, <code>земельн</code>) або натисніть кнопку теми вище.</div>`;
          return;
        }
        const tokens = q.toLowerCase().split(/\s+/).filter(Boolean);
        const all = edrsrIndex.filter((r) => {
          if (jFilter && !String(r.justice || "").toLowerCase().includes(jFilter)) return false;
          if (!tokens.length) return true;
          const hay = [r.cause_num, r.doc_id, r.category, r.justice, r.court, r.judge, r.type].filter(Boolean).join(" ").toLowerCase();
          return tokens.every((t) => hay.includes(t));
        });
        const shown = all.slice(0, 20);
        if (!shown.length) {
          const link = /^\d{6,12}$/.test(q) ? `https://reyestr.court.gov.ua/Review/${encodeURIComponent(q)}` : `https://www.google.com/search?q=${encodeURIComponent("site:reyestr.court.gov.ua " + q)}`;
          box.innerHTML = `<div class="res-box res-warn"><strong>У базі ВС збігів не знайдено («${esc(q || jFilter)}»).</strong> Можливо, це рішення місцевого/апеляційного суду або ШІ-галюцинація.<div class="btn-row"><a class="btn sm" href="${link}" target="_blank" rel="noopener noreferrer">Перевірити в повному ЄДРСР ↗</a></div></div>`;
          return;
        }
        box.innerHTML = `<div style="font-size:12px; color:var(--slate-700); margin-bottom:6px;">Знайдено записів у базі ВС: <strong>${all.length}</strong>${all.length > 20 ? " (показано 20 найсвіжіших)" : ""}</div>` +
          shown.map((m, idx) => `
            <div class="res-box res-ok">
              <div style="display:flex; justify-content:space-between; gap:8px; flex-wrap:wrap; align-items:flex-start;">
                <div style="flex:1; min-width:220px;">
                  <strong>Справа № ${esc(m.cause_num || "—")}</strong> <span style="font-size:12px; color:var(--slate-500);">(ID: ${esc(m.doc_id || "—")})</span>
                  <div class="tags">
                    ${m.justice ? `<span class="tag just">${esc(m.justice)}</span>` : ""}
                    ${m.category ? `<span class="tag cat">${esc(m.category)}</span>` : ""}
                  </div>
                  <div style="font-size:12px; color:var(--slate-700);">${esc(m.court || "")} • ${esc(m.type || "Рішення")} від ${esc(m.date || "—")}${m.judge ? " • Суддя: " + esc(m.judge) : ""}</div>
                </div>
                <div class="btn-row" style="margin-top:0;">
                  <a class="btn sm" href="${esc(m.url || ("https://reyestr.court.gov.ua/Review/" + m.doc_id))}" target="_blank" rel="noopener noreferrer">ЄДРСР ↗</a>
                  ${m.rtf ? `<a class="btn sm" href="${esc(m.rtf)}" target="_blank" rel="noopener noreferrer">RTF ↗</a>` : ""}
                  <button class="btn sm primary" data-add="${idx}" type="button">+ У трекер</button>
                </div>
              </div>
            </div>
          `).join("");
        box.querySelectorAll("button[data-add]").forEach((b) => {
          b.addEventListener("click", () => addRecordToTracker(shown[Number(b.dataset.add)], "База ВС ДСАУ"));
        });
      }

      function runAiAudit() {
        const text = (document.getElementById("aiText").value || "").trim();
        const box = document.getElementById("aiAuditResults");
        if (!text) { box.innerHTML = `<div class="res-box res-info">Вставте текст від ШІ з номерами справ для перевірки.</div>`; return; }
        const set = new Set();
        const r1 = /\b\d{2,4}\/\d{1,6}\/\d{2,4}(?:-[а-яіїєґa-z0-9]+)?\b/gi;
        const r2 = /\b\d{1,2}-\d{1,6}\/\d{2,4}\b/gi;
        const r3 = /Review\/(\d{6,12})/gi;
        let m;
        while ((m = r1.exec(text))) set.add(m[0]);
        while ((m = r2.exec(text))) set.add(m[0]);
        while ((m = r3.exec(text))) set.add(m[1]);
        const list = Array.from(set);
        if (!list.length) { box.innerHTML = `<div class="res-box res-info">У тексті не знайдено номерів справ формату <code>XXX/XXXX/XX</code>.</div>`; return; }
        let ok = 0; const hits = [];
        const htmlRows = list.map((cite) => {
          const norm = cite.toLowerCase();
          const hit = edrsrIndex.find((r) => String(r.cause_num || "").toLowerCase() === norm || String(r.doc_id || "").toLowerCase() === norm || String(r.cause_num || "").toLowerCase().includes(norm));
          if (hit) {
            ok++; const hi = hits.length; hits.push(hit);
            return `<div class="res-box res-ok"><div style="display:flex; justify-content:space-between; gap:8px; flex-wrap:wrap;"><div><strong>✓ ПІДТВЕРДЖЕНО: ${esc(cite)}</strong><div style="font-size:12px;">${esc(hit.court)} • ${esc(hit.type)} від ${esc(hit.date)}${hit.category ? " • " + esc(hit.category) : ""}</div></div><div class="btn-row" style="margin-top:0;"><a class="btn sm" href="${esc(hit.url)}" target="_blank" rel="noopener noreferrer">ЄДРСР ↗</a><button class="btn sm primary" data-aiadd="${hi}" type="button">+ У трекер</button></div></div></div>`;
          }
          const gUrl = `https://www.google.com/search?q=${encodeURIComponent('site:reyestr.court.gov.ua "' + cite + '"')}`;
          return `<div class="res-box res-warn"><div style="display:flex; justify-content:space-between; gap:8px; flex-wrap:wrap;"><div><strong>⚠ НЕ ЗНАЙДЕНО В БАЗІ ВС: ${esc(cite)}</strong><div style="font-size:12px; color:#991b1b;">Ризик ШІ-галюцинації або рішення іншого суду / року — перевірте вручну!</div></div><a class="btn sm" href="${gUrl}" target="_blank" rel="noopener noreferrer">Перевірити в ЄДРСР ↗</a></div></div>`;
        }).join("");
        box.innerHTML = `<div class="res-box res-info"><strong>Підсумок аудиту:</strong> згадок — <strong>${list.length}</strong> • підтверджено — <strong style="color:var(--green);">${ok}</strong> • потребує перевірки — <strong style="color:var(--red);">${list.length - ok}</strong></div>` + htmlRows;
        box.querySelectorAll("button[data-aiadd]").forEach((b) => {
          b.addEventListener("click", () => addRecordToTracker(hits[Number(b.dataset.aiadd)], "Аудит ШІ"));
        });
      }

      fetch("data/edrsr_sc_index.json")
        .then((r) => (r.ok ? r.json() : null))
        .then((data) => {
          if (data && Array.isArray(data.records) && data.records.length) {
            edrsrIndex = data.records;
            document.getElementById("indexBadge").textContent = `База ВС: ${edrsrIndex.length} записів (оновлено ${data.updated_at || ""})`;
          } else {
            document.getElementById("indexBadge").textContent = `База індексу: ${edrsrIndex.length} записи (демо)`;
          }
        })
        .catch(() => { document.getElementById("indexBadge").textContent = `База індексу: ${edrsrIndex.length} записи (демо)`; });

      document.querySelectorAll(".tab-btn").forEach((b) => b.addEventListener("click", () => switchTab(b.dataset.tab)));
      const qVal = () => (document.getElementById("quickQuery").value || "").trim();
      document.getElementById("btnQuickSC").addEventListener("click", () => { document.getElementById("edrsrQuery").value = qVal(); switchTab("tracker"); renderSearch(); });
      document.getElementById("btnQuickRada").addEventListener("click", () => window.open(qVal() ? `https://www.google.com/search?q=${encodeURIComponent("site:zakon.rada.gov.ua " + qVal())}` : "https://zakon.rada.gov.ua/", "_blank"));
      document.getElementById("btnQuickSupreme").addEventListener("click", () => window.open(qVal() ? `https://www.google.com/search?q=${encodeURIComponent("site:supreme.court.gov.ua " + qVal())}` : "https://supreme.court.gov.ua/", "_blank"));
      document.getElementById("btnQuickEdrsr").addEventListener("click", () => window.open(qVal() ? `https://www.google.com/search?q=${encodeURIComponent("site:reyestr.court.gov.ua " + qVal())}` : "https://reyestr.court.gov.ua/", "_blank"));
      document.getElementById("btnQuickHudoc").addEventListener("click", () => window.open(qVal() ? `https://www.google.com/search?q=${encodeURIComponent("site:hudoc.echr.coe.int Ukraine " + qVal())}` : "https://hudoc.echr.coe.int/", "_blank"));
      document.getElementById("btnSearchSC").addEventListener("click", renderSearch);
      document.getElementById("justiceFilter").addEventListener("change", renderSearch);
      document.getElementById("edrsrQuery").addEventListener("keydown", (e) => { if (e.key === "Enter") { e.preventDefault(); renderSearch(); } });
      document.getElementById("btnOpenById").addEventListener("click", () => {
        const q = (document.getElementById("edrsrQuery").value || "").trim();
        window.open(/^\d{6,12}$/.test(q) ? `https://reyestr.court.gov.ua/Review/${encodeURIComponent(q)}` : "https://reyestr.court.gov.ua/", "_blank");
      });
      document.querySelectorAll("#topicChips .chip").forEach((c) => c.addEventListener("click", () => { document.getElementById("edrsrQuery").value = c.dataset.q; renderSearch(); }));
      document.getElementById("btnAuditAI").addEventListener("click", runAiAudit);
      document.getElementById("btnClearAI").addEventListener("click", () => { document.getElementById("aiText").value = ""; document.getElementById("aiAuditResults").innerHTML = ""; });
      document.getElementById("btnDemoAI").addEventListener("click", () => {
        const real = (edrsrIndex[0] && edrsrIndex[0].cause_num) ? edrsrIndex[0].cause_num : "903/602/24";
        document.getElementById("aiText").value = `За практикою Верховного Суду у справі № ${real}, суд перевіряє чинну редакцію норми на дату правовідносин. Водночас у вигаданій постанові ВС у справі № 755/99999/26 суд нібито скасував позовну давність.`;
        runAiAudit();
      });
      document.getElementById("addSourceForm").addEventListener("submit", (e) => {
        e.preventDefault();
        state.sources.push({
          title: document.getElementById("srcTitle").value.trim(),
          level: document.getElementById("srcLevel").value,
          url: document.getElementById("srcUrl").value.trim(),
          note: document.getElementById("srcNote").value.trim(),
          checkedAt: new Date().toISOString().slice(0, 10)
        });
        e.target.reset(); save(); renderTracker(); toast("Джерело додано");
      });
      document.getElementById("btnCopyReport").addEventListener("click", () => {
        const lines = [
          `ПРОТОКОЛ ВЕРИФІКАЦІЇ ПРАВОВОГО ПОШУКУ (ІПП № 20)`,
          `Кейс: ${state.caseCode || "—"} | Галузь: ${state.caseBranch}`,
          `Дати: виникнення ${state.caseDate || "—"}, порушення ${state.caseDisputeDate || "—"}`,
          ``,
          `ПЕРЕВІРЕНІ ДЖЕРЕЛА (${state.sources.length}):`,
          ...state.sources.map((s, i) => `${i + 1}. [Рівень ${s.level}] ${s.title} (${s.checkedAt}) ${s.url || ""} ${s.note ? "— " + s.note : ""}`)
        ];
        navigator.clipboard.writeText(lines.join("\n")).then(() => toast("Звіт скопійовано")).catch(() => toast("Не вдалося скопіювати"));
      });
      document.getElementById("btnPrint").addEventListener("click", () => window.print());
      document.getElementById("btnExportJson").addEventListener("click", () => {
        const blob = new Blob([JSON.stringify(state, null, 2)], { type: "application/json" });
        const a = document.createElement("a"); a.href = URL.createObjectURL(blob); a.download = `${state.caseCode || "protocol"}.json`; a.click();
      });
      document.getElementById("btnClearTracker").addEventListener("click", () => { state.sources = []; save(); renderTracker(); toast("Трекер очищено"); });
      document.getElementById("btnResetChecks").addEventListener("click", () => { state.checks = {}; save(); renderSteps(); renderProgress(); toast("Позначки скинуто"); });
      document.getElementById("btnLoadDemo").addEventListener("click", () => {
        state.caseCode = "CASE-2026-DEMO"; state.caseBranch = "Цивільне / договірне право";
        state.caseDate = "2023-05-10"; state.caseDisputeDate = "2026-02-15";
        document.getElementById("caseCode").value = state.caseCode;
        document.getElementById("caseDate").value = state.caseDate;
        document.getElementById("caseDisputeDate").value = state.caseDisputeDate;
        document.getElementById("flagAI").checked = true; document.getElementById("flagMartial").checked = true;
        save(); toast("Приклад завантажено");
      });
      ["caseCode", "caseBranch", "caseDate", "caseDisputeDate"].forEach((id) => {
        document.getElementById(id).addEventListener("change", (e) => { state[id] = e.target.value; save(); });
      });

      load();
      ["caseCode", "caseBranch", "caseDate", "caseDisputeDate"].forEach((id) => { if (state[id]) document.getElementById(id).value = state[id]; });
      renderSteps();
      renderTracker();
    })();
  </script>
</body>
</html>
