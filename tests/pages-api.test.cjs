const { test } = require('node:test');
const assert = require('node:assert/strict');
const { readFileSync } = require('node:fs');
const vm = require('node:vm');

test('Pages adapter loads relative URLs, persists progress, resets, and rejects lab execution', async () => {
  const storage = new Map();
  const context = {
    window: {},
    location: { pathname: '/skillforge-for-data-engineering/' },
    localStorage: {
      getItem: key => storage.get(key) || null,
      setItem: (key, value) => storage.set(key, value),
      removeItem: key => storage.delete(key)
    },
    fetch: async url => {
      assert.equal(url, 'curriculum.json');
      return { ok: true, json: async () => ({ classes: [{ id: 'intro' }], schema: [] }) };
    }
  };
  const source = readFileSync('static/js/pages-api.js', 'utf8');
  vm.runInNewContext(source, context);
  let api = context.window.AcademyApi;
  assert.equal((await api.getCurriculum()).classes[0].id, 'intro');
  await api.completeClass('intro');
  vm.runInNewContext(source, context);
  api = context.window.AcademyApi;
  assert.equal((await api.getProgress()).progress['intro:class'].quiz_passed, true);
  assert.equal((await api.runPython('print(1)')).ok, false);
  assert.equal((await api.runSql('select 1')).ok, false);
  await api.resetProgress();
  assert.equal(Object.keys((await api.getProgress()).progress).length, 0);
});
