// Classroom portal navigation, labs, quizzes, and saved progress.
let CLASSES = [];
let SCHEMA = [];
let PROGRESS = {};
let currentClassId = null;

async function init() {
  initializeTheme();
  const [curRes, progRes] = await Promise.all([
    AcademyApi.getCurriculum(),
    AcademyApi.getProgress()
  ]);
  CLASSES = curRes.classes;
  SCHEMA = curRes.schema;
  PROGRESS = progRes.progress || {};
  renderSidebar();
  showRoadmap();
}

function initializeTheme() {
  const savedTheme = localStorage.getItem("academy-theme");
  applyTheme(savedTheme === "light" ? "light" : "dark");
}

function toggleTheme() {
  const currentTheme = document.documentElement.dataset.theme;
  applyTheme(currentTheme === "light" ? "dark" : "light");
}

function applyTheme(theme) {
  document.documentElement.dataset.theme = theme;
  localStorage.setItem("academy-theme", theme);

  const nextTheme = theme === "dark" ? "light" : "dark";
  document.getElementById("themeToggleLabel").textContent = `${nextTheme} mode`;
  document.getElementById("themeToggleIcon").textContent = theme === "dark" ? "☼" : "☾";
  document.getElementById("themeToggle").setAttribute(
    "aria-label",
    `Switch to ${nextTheme} theme`
  );
  document.getElementById("themeToggle").title = `Switch to ${nextTheme} theme`;
}

async function copyReferenceCode(button) {
  const codeBlock = button.closest(".reference-code");
  const code = codeBlock.querySelector("pre").textContent;
  const originalLabel = button.textContent;

  try {
    if (!navigator.clipboard || !navigator.clipboard.writeText) {
      throw new Error("Clipboard access is unavailable in this browser.");
    }
    await navigator.clipboard.writeText(code);
    button.textContent = "Copied";
  } catch (error) {
    console.error("Could not copy the reference code.", error);
    button.textContent = "Copy failed";
  }

  window.setTimeout(() => {
    if (button.isConnected) button.textContent = originalLabel;
  }, 1600);
}

function isClassDone(classId) {
  const progress = PROGRESS[`${classId}:class`];
  return progress && (progress.practice_passed || progress.quiz_passed);
}

function countCompleted() {
  return {
    done: CLASSES.filter(lesson => isClassDone(lesson.id)).length,
    total: CLASSES.length
  };
}

function renderSidebar() {
  const { done, total } = countCompleted();
  const pct = total ? Math.round((done / total) * 100) : 0;
  document.getElementById("progressFill").style.width = `${pct}%`;
  document.getElementById("progressText").textContent = `${done} / ${total} classes`;
  document.getElementById("progressPct").textContent = `${pct}%`;

  const nav = document.getElementById("skillNav");
  nav.innerHTML = "";
  const units = [...new Set(CLASSES.map(lesson => lesson.unit))];
  for (const unit of units) {
    const sec = document.createElement("div");
    sec.className = "nav-section";
    sec.textContent = unit;
    nav.appendChild(sec);

    for (const lesson of CLASSES.filter(item => item.unit === unit)) {
      const btn = document.createElement("button");
      btn.className = "skill-btn" + (currentClassId === lesson.id ? " active" : "");
      btn.onclick = () => selectClass(lesson.id);
      btn.innerHTML = `
        <span>${String(lesson.sequence).padStart(2, "0")} · ${escapeHtml(lesson.title)}</span>
        <span class="skill-badge ${isClassDone(lesson.id) ? "done" : ""}">${isClassDone(lesson.id) ? "✓" : ""}</span>
      `;
      nav.appendChild(btn);
    }
  }
}

function showRoadmap() {
  currentClassId = null;
  renderSidebar();
  document.getElementById("roadmapNavBtn").classList.add("active");
  const main = document.getElementById("mainContent");
  const { done, total } = countCompleted();
  const completion = total ? Math.round((done / total) * 100) : 0;
  const startLabel = done === total ? "Review first class" : done ? "Continue class sequence" : "Begin Class 1";
  const units = [...new Set(CLASSES.map(lesson => lesson.unit))];
  main.innerHTML = `
    ${AcademyApi.isStatic ? '<div class="dashboard-note"><strong>SkillForge online:</strong> Lessons and knowledge checks work here. Progress is saved only in this browser. To execute SQL and Python labs, download the repository and run the local app.</div>' : ''}
    <section class="dashboard-hero">
      <div class="hero-kicker">Instructor-led course · flexible schedule</div>
      <h2>Teach the foundations.<br>Build toward the platform.</h2>
      <p>A guided sequence for teaching data engineering from the beginning: Python and data concepts, SQL from SELECT to joins, then ETL, warehousing, Azure, Fabric, Power BI, governance, and production leadership.</p>
      <div class="hero-actions">
        <button class="btn btn-primary" onclick="resumeLearning()">${startLabel} <span aria-hidden="true">→</span></button>
        <button class="btn" onclick="document.getElementById('classSearch').focus()">Find a class</button>
      </div>
      <div class="hero-stats">
        <span><strong>${total}</strong> ordered classes</span>
        <span><strong>${units.length}</strong> course units</span>
        <span><strong>Prerequisites</strong> shown in each class</span>
      </div>
    </div>

    <div class="dashboard-metrics">
      <div class="metric-card"><div class="metric-value">${completion}%</div><div class="metric-label">Path completed</div></div>
      <div class="metric-card"><div class="metric-value">${done} / ${total}</div><div class="metric-label">Classes completed</div></div>
      <div class="metric-card"><div class="metric-value">${units.length}</div><div class="metric-label">Ordered course units</div></div>
    </div>

    <section class="track-section">
      <div class="section-heading">
        <div><div class="section-kicker">Class sequence</div><h3>Teach in prerequisite order</h3></div>
        <input id="classSearch" class="track-search" type="search" placeholder="Search classes, skills, or tools…" aria-label="Search class sequence" oninput="filterClasses()">
      </div>
      ${units.map(unit => `
        <div class="track-group">
          <h4>${escapeHtml(unit)}</h4>
          <div class="track-grid">
            ${CLASSES.filter(lesson => lesson.unit === unit).map(lesson => {
        const searchText = `${lesson.title} ${lesson.unit} ${lesson.summary} ${lesson.outcomes.join(" ")} ${lesson.pre_reads.map(read => read.title).join(" ")}`.toLowerCase();
        const prerequisiteTitles = lesson.prerequisites.map(id => CLASSES.find(item => item.id === id)?.title).filter(Boolean);
        return `
          <button class="track-card" data-search="${escapeHtml(searchText)}" onclick="selectClass('${lesson.id}')">
            <div class="track-card-top"><span>Class ${String(lesson.sequence).padStart(2, "0")}</span><span>${isClassDone(lesson.id) ? "Complete" : "Ready to teach"}</span></div>
            <h5>${escapeHtml(lesson.title)}</h5>
            <p>${escapeHtml(lesson.summary)}</p>
            <div class="track-card-footer"><span>${prerequisiteTitles.length ? `First: ${escapeHtml(prerequisiteTitles[0])}` : "No prerequisites"}</span><span>Open class →</span></div>
            <div class="track-progress"><span class="${isClassDone(lesson.id) ? "complete" : ""}"></span></div>
          </button>
        `;
      }).join("")}
          </div>
        </div>
      `).join("")}
      <div id="noClassesFound" class="empty-state" hidden>No classes match that search. Try another skill or topic.</div>
    </section>

    <div class="dashboard-note"><strong>Instructor flow:</strong> Start at Class 1 and use Previous/Next Class to teach the sequence. Each class includes a teaching outline, live-demo pattern, runnable lab, check for understanding, discussion prompt, and pre-reading. You can still open any class to adapt the lesson.</div>
    <div class="dashboard-note secondary"><strong>Local practice:</strong> SQL labs use SQLite; Python labs use the local app's Python process. DAX, T-SQL, NumPy/pandas, and cloud pipeline snippets are reference material unless explicitly labelled as a runnable lab.</div>
  `;
}

function resumeLearning() {
  const next = CLASSES.find(lesson => !isClassDone(lesson.id)) || CLASSES[0];
  if (next) selectClass(next.id);
}

function filterClasses() {
  const query = document.getElementById("classSearch").value.trim().toLowerCase();
  let visible = 0;
  document.querySelectorAll(".track-card").forEach(card => {
    const matches = card.dataset.search.includes(query);
    card.style.display = matches ? "" : "none";
    if (matches) visible++;
  });
  document.querySelectorAll(".track-group").forEach(group => {
    const hasVisibleTrack = [...group.querySelectorAll(".track-card")].some(card => card.style.display !== "none");
    group.style.display = hasVisibleTrack ? "" : "none";
  });
  document.getElementById("noClassesFound").hidden = visible > 0;
}

function selectClass(classId) {
  currentClassId = classId;
  document.getElementById("roadmapNavBtn").classList.remove("active");
  renderSidebar();
  renderModule();
}

function escapeHtml(str) {
  return String(str)
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;")
    .replace(/'/g, "&#39;");
}

function renderModule() {
  const mod = CLASSES.find(lesson => lesson.id === currentClassId);
  const practice = mod.practice;
  const isSql = practice.type === "sql";
  const currentIndex = CLASSES.findIndex(lesson => lesson.id === mod.id);
  const previousClass = CLASSES[currentIndex - 1];
  const nextClass = CLASSES[currentIndex + 1];
  const prerequisites = mod.prerequisites.map(id => CLASSES.find(lesson => lesson.id === id)).filter(Boolean);
  const preReadsHtml = mod.pre_reads.map(read => `
    <li class="preread-item">
      <a href="${escapeHtml(read.url)}" target="_blank" rel="noopener noreferrer">${escapeHtml(read.title)} ↗</a>
      <span>${escapeHtml(read.reason)}</span>
    </li>
  `).join("");
  const prerequisiteHtml = prerequisites.length
    ? prerequisites.map(lesson => `<span class="meta-chip">${isClassDone(lesson.id) ? "✓ " : ""}Class ${lesson.sequence}: ${escapeHtml(lesson.title)}</span>`).join("")
    : `<span class="meta-chip">No prerequisites — start here</span>`;
  const conceptsHtml = mod.classroom.teaching_steps.map((step, index) => `
    <div class="concept">
      <h4>${index + 1}. ${escapeHtml(step.heading)}</h4>
      <p>${escapeHtml(step.detail)}</p>
    </div>
  `).join("");
  const screenshotCardsHtml = (mod.screenshots || []).map((screenshot, index) => `
    <figure class="portal-screenshot">
      <a
        class="portal-screenshot-image"
        href="${escapeHtml(screenshot.image_url)}"
        target="_blank"
        rel="noopener noreferrer"
        aria-label="Open full image: ${escapeHtml(screenshot.title)}"
      >
        <img
          src="${escapeHtml(screenshot.image_url)}"
          alt="${escapeHtml(screenshot.alt)}"
          loading="lazy"
          decoding="async"
          referrerpolicy="no-referrer"
          aria-describedby="screenshot-caption-${mod.sequence}-${index}"
        >
      </a>
      <figcaption id="screenshot-caption-${mod.sequence}-${index}">
        <span>${escapeHtml(screenshot.caption)}</span>
        <a href="${escapeHtml(screenshot.source_url)}" target="_blank" rel="noopener noreferrer">
          Open Microsoft Learn source ↗
        </a>
        <span class="screenshot-fallback" hidden>
          This image could not be loaded. Open the Microsoft Learn source for the current documentation.
        </span>
      </figcaption>
    </figure>
  `).join("");
  const screenshotSectionHtml = screenshotCardsHtml
    ? `
      <section class="card portal-screenshots">
        <h3>Microsoft portal reference</h3>
        <p class="card-intro">Official Microsoft Learn visuals for this topic. Open an image to view it full size, or follow its source for current details.</p>
        <div class="portal-screenshot-grid">${screenshotCardsHtml}</div>
      </section>
    `
    : "";

  const schemaHtml = isSql ? `
    <details class="schema-details">
      <summary class="schema-summary">
        View Practice SQLite Schema (customers, orders, products, order_items)
      </summary>
      <div class="schema-grid">
        ${SCHEMA.map(t => `
          <div class="schema-card">
            <strong>${t.table} (${t.row_count} rows)</strong>
            ${t.columns.map(c => `${c.name} <span class="schema-column-type">${c.type}${c.pk ? " PK" : ""}</span>`).join("<br>")}
          </div>
        `).join("")}
      </div>
    </details>
  ` : "";

  const main = document.getElementById("mainContent");
  main.innerHTML = `
    <div class="skill-header">
      <span class="cat-pill">${escapeHtml(mod.unit)}</span>
      <h2>Class ${String(mod.sequence).padStart(2, "0")} of ${CLASSES.length}: ${escapeHtml(mod.title)}</h2>
      <p>${escapeHtml(mod.summary)}</p>
      <div class="module-meta">
        <span class="meta-chip">${isClassDone(mod.id) ? "Class complete" : "Instructor-led session"}</span>
        <span class="meta-chip">${isSql ? "SQL" : "Python"} hands-on lab</span>
        <span class="meta-chip">Pre-reading before class</span>
      </div>
    </div>

    <div class="class-nav">
      <button class="btn" ${previousClass ? `onclick="selectClass('${previousClass.id}')"` : "disabled"}>← Previous class</button>
      <span>Class ${mod.sequence} / ${CLASSES.length}</span>
      <button class="btn btn-primary" ${nextClass ? `onclick="selectClass('${nextClass.id}')"` : "disabled"}>${nextClass ? "Next class →" : "End of course"}</button>
    </div>

    <div class="card preread-card">
      <h3>Pre-read before teaching</h3>
      <p class="card-intro">Share these short readings ahead of class. Links open in a new tab.</p>
      <ul class="preread-list">${preReadsHtml}</ul>
      <h4 class="subheading">Prerequisites</h4>
      <div class="module-meta">${prerequisiteHtml}</div>
    </div>

    <div class="card classroom-card">
      <h3>Instructor guide</h3>
      <div class="opening-question"><strong>Open with:</strong> ${escapeHtml(mod.classroom.opening_question)}</div>
      <ol class="teaching-outline">
        ${mod.classroom.teaching_steps.map(step => `<li><strong>${escapeHtml(step.heading)}:</strong> ${escapeHtml(step.detail)}</li>`).join("")}
        <li>${escapeHtml(mod.classroom.live_demo_prompt)}</li>
        <li>Invite learners to try the guided exercise, then discuss: ${escapeHtml(mod.classroom.discussion_prompt)}</li>
        <li>Close with the knowledge check and recap: ${escapeHtml(mod.classroom.recap)}</li>
      </ol>
    </div>

    <div class="card">
      <h3>Explain the concept</h3>
      ${conceptsHtml}
    </div>

    <div class="card">
      <h3>Live demo reference</h3>
      <p class="card-intro">${escapeHtml(mod.classroom.live_demo_prompt)}</p>
      <div class="reference-code">
        <button class="copy-button" type="button" onclick="copyReferenceCode(this)">Copy</button>
        <pre>${escapeHtml(mod.code_example)}</pre>
      </div>
    </div>

    ${screenshotSectionHtml}

    <div class="card">
      <h3>Run the class lab · ${isSql ? "SQL" : "Python"}</h3>
      <p class="lab-context">${AcademyApi.isStatic ? "Online reference exercise: edit and review code here. To execute it, download the repository and run python app.py locally. Complete the knowledge check below to save progress in this browser." : isSql ? "Runs against the local SQLite practice database." : "Runs in the local Python practice environment."}</p>
      <p class="lab-prompt">${mod.practice.prompt}</p>
      ${schemaHtml}
      <textarea class="editor" id="codeEditor">${escapeHtml(practice.starter_code)}</textarea>
      <div class="btn-row">
        <button class="btn btn-primary" onclick="runCode()" ${AcademyApi.isStatic ? 'disabled title="Lab execution requires the local app"' : ''}>${AcademyApi.isStatic ? 'Run in local app' : `▶ Run ${isSql ? "SQL" : "Python"}`}</button>
        <button class="btn" onclick="toggleHint()">💡 Hint</button>
        <button class="btn" onclick="loadSolution()">👀 Load Solution</button>
      </div>
      <div id="hintBox" class="status-banner status-warn" hidden>${escapeHtml(practice.hint)}</div>
      <div id="runStatus"></div>
      <div id="runOutput" class="output-box" hidden></div>
    </div>

    <div class="card">
      <h3>Knowledge Check</h3>
      <div id="quizContainer">
        ${mod.quiz.map((q, qi) => `
          <div class="quiz-item">
            <div class="quiz-question">${qi + 1}. ${escapeHtml(q.question)}</div>
            ${q.options.map((opt, oi) => `
              <label class="quiz-opt">
                <input type="radio" name="q_${qi}" value="${oi}"> ${escapeHtml(opt)}
              </label>
            `).join("")}
            <div id="qfb_${qi}"></div>
          </div>
        `).join("")}
      </div>
      <button class="btn btn-primary quiz-submit" onclick="submitQuiz()">Check Answers</button>
      <div id="quizStatus"></div>
    </div>

    <div class="class-nav class-nav-bottom">
      <button class="btn" ${previousClass ? `onclick="selectClass('${previousClass.id}')"` : "disabled"}>← Previous class</button>
      <span>${isClassDone(mod.id) ? "Progress saved" : AcademyApi.isStatic ? "Complete the knowledge check to save progress in this browser" : "Complete the lab or knowledge check to save progress"}</span>
      <button class="btn btn-primary" ${nextClass ? `onclick="selectClass('${nextClass.id}')"` : "disabled"}>${nextClass ? "Next class →" : "End of course"}</button>
    </div>
  `;

  main.querySelectorAll(".portal-screenshot img").forEach(image => {
    image.addEventListener("error", () => {
      image.closest(".portal-screenshot").classList.add("is-unavailable");
      image.closest(".portal-screenshot").querySelector(".screenshot-fallback").hidden = false;
    });
  });
}

function toggleHint() {
  const el = document.getElementById("hintBox");
  el.hidden = !el.hidden;
}

function loadSolution() {
  const lesson = CLASSES.find(item => item.id === currentClassId);
  document.getElementById("codeEditor").value = lesson.practice.solution;
}

async function runCode() {
  const lesson = CLASSES.find(item => item.id === currentClassId);
  const practice = lesson.practice;
  const code = document.getElementById("codeEditor").value;
  const res = practice.type === "sql"
    ? await AcademyApi.runSql(code, currentClassId)
    : await AcademyApi.runPython(code, currentClassId);

  const statusEl = document.getElementById("runStatus");
  const outEl = document.getElementById("runOutput");
  outEl.hidden = false;

  if (!res.ok) {
    statusEl.innerHTML = `<div class="status-banner status-err">Error: ${escapeHtml(res.error)}</div>`;
    outEl.innerHTML = `<pre>${escapeHtml(res.output || res.error)}</pre>`;
    return;
  }

  if (res.passed) {
    statusEl.innerHTML = `<div class="status-banner status-ok">✅ ${escapeHtml(res.feedback)} (${res.execution_ms} ms)</div>`;
    PROGRESS = (await AcademyApi.getProgress()).progress;
    renderSidebar();
    const progressLabel = document.querySelector(".class-nav-bottom span");
    if (progressLabel) progressLabel.textContent = "Progress saved";
  } else if (res.feedback) {
    statusEl.innerHTML = `<div class="status-banner status-warn">⚠️ ${escapeHtml(res.feedback)} (${res.execution_ms} ms)</div>`;
  } else {
    statusEl.innerHTML = `<div class="status-banner status-ok">Executed in ${res.execution_ms} ms</div>`;
  }

  if (practice.type === "sql") {
    if (res.columns && res.columns.length) {
      outEl.innerHTML = `
        <table class="result-table">
          <thead><tr>${res.columns.map(c => `<th>${escapeHtml(c)}</th>`).join("")}</tr></thead>
          <tbody>
            ${res.rows.map(row => `<tr>${row.map(v => `<td>${escapeHtml(v === null ? "NULL" : v)}</td>`).join("")}</tr>`).join("")}
          </tbody>
        </table>
      `;
    } else {
      outEl.textContent = "Query returned 0 columns.";
    }
  } else {
    outEl.innerHTML = `<pre>${escapeHtml(res.output)}</pre>`;
  }
}

async function submitQuiz() {
  const lesson = CLASSES.find(item => item.id === currentClassId);
  const quiz = lesson.quiz;
  let correct = 0;

  quiz.forEach((q, qi) => {
    const chosen = document.querySelector(`input[name="q_${qi}"]:checked`);
    const fb = document.getElementById(`qfb_${qi}`);
    if (!chosen) {
      fb.innerHTML = `<div class="status-banner status-warn">Please select an answer.</div>`;
      return;
    }
    const val = parseInt(chosen.value, 10);
    if (val === q.answer) {
      correct++;
      fb.innerHTML = `<div class="status-banner status-ok">✅ Correct! ${escapeHtml(q.explanation)}</div>`;
    } else {
      fb.innerHTML = `<div class="status-banner status-err">❌ Not quite. ${escapeHtml(q.explanation)}</div>`;
    }
  });

  const status = document.getElementById("quizStatus");
  if (correct === quiz.length) {
    status.innerHTML = `<div class="status-banner status-ok">🎉 Passed (${correct}/${quiz.length})! Class marked complete.</div>`;
    const res = await AcademyApi.completeClass(currentClassId);
    PROGRESS = res.progress;
    renderSidebar();
    const progressLabel = document.querySelector(".class-nav-bottom span");
    if (progressLabel) progressLabel.textContent = "Progress saved";
  } else {
    status.innerHTML = `<div class="status-banner status-warn">Score: ${correct}/${quiz.length}. Review the explanations and try again!</div>`;
  }
}

async function resetProgress() {
  if (!confirm("Reset all saved learning progress?")) return;
  const res = await AcademyApi.resetProgress();
  PROGRESS = res.progress || {};
  renderSidebar();
  if (currentClassId) renderModule();
  else showRoadmap();
}

init().catch(error => {
  document.getElementById("mainContent").innerHTML = `<div class="status-banner status-err">${escapeHtml(error.message)} Check that browser storage is enabled, then reload.</div>`;
});
