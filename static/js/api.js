// Keep HTTP details out of the classroom UI code.
async function requestJson(url, options) {
  const response = await fetch(url, options);
  const payload = await response.json();
  if (!response.ok) {
    throw new Error(payload.error || `Request failed with status ${response.status}.`);
  }
  return payload;
}

function postJson(url, payload) {
  return requestJson(url, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload)
  });
}

window.AcademyApi = Object.freeze({
  getCurriculum: () => requestJson("/api/curriculum"),
  getProgress: () => requestJson("/api/progress"),
  runSql: (query, classId) => postJson("/api/run-sql", {
    query,
    class_id: classId
  }),
  runPython: (code, classId) => postJson("/api/run-python", {
    code,
    class_id: classId
  }),
  completeClass: classId => postJson("/api/complete", {
    class_id: classId,
    quiz_passed: true
  }),
  resetProgress: () => postJson("/api/reset-progress", {})
});
