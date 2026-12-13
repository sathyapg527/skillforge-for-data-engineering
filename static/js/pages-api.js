// GitHub Pages adapter: curriculum and quizzes work without a Python server.
(() => {
  const key = `skillforge-progress-v1:${location.pathname.replace(/index\.html$/, "")}`;
  function readProgress() {
    const saved = JSON.parse(localStorage.getItem(key) || "{}");
    return saved && typeof saved === "object" && !Array.isArray(saved) ? saved : {};
  }
  const localLab = async () => ({
    ok: false,
    error: "Run the downloaded local app to execute SQL and Python labs. Knowledge checks work on this site."
  });
  window.AcademyApi = Object.freeze({
    isStatic: true,
    getCurriculum: async () => {
      const response = await fetch("curriculum.json");
      if (!response.ok) throw new Error("Could not load the curriculum. Please reload the page.");
      return response.json();
    },
    getProgress: async () => ({ progress: readProgress() }),
    completeClass: async classId => {
      const progress = readProgress();
      progress[`${classId}:class`] = { quiz_passed: true, practice_passed: false };
      localStorage.setItem(key, JSON.stringify(progress));
      return { ok: true, progress };
    },
    resetProgress: async () => {
      localStorage.removeItem(key);
      return { ok: true, progress: {} };
    },
    runSql: localLab,
    runPython: localLab
  });
})();
