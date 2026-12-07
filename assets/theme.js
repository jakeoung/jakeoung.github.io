(() => {
  const key = 'cip-theme';
  const valid = new Set(['system', 'light', 'dark']);
  const media = window.matchMedia('(prefers-color-scheme: dark)');
  let preference = 'system';
  try {
    const saved = localStorage.getItem(key);
    if (valid.has(saved)) preference = saved;
  } catch (_) { /* Keep the control usable when browser storage is unavailable. */ }
  const apply = () => {
    document.documentElement.dataset.theme = preference === 'system'
      ? (media.matches ? 'dark' : 'light') : preference;
    const control = document.getElementById('theme-toggle');
    if (control) {
      const dark = document.documentElement.dataset.theme === 'dark';
      control.setAttribute('aria-pressed', String(dark));
      control.title = dark ? 'Switch to light mode' : 'Switch to dark mode';
    }
  };
  apply();
  media.addEventListener('change', apply);
  window.addEventListener('storage', (event) => {
    if (event.key === key || event.key === null) {
      preference = valid.has(event.newValue) ? event.newValue : 'system';
      apply();
    }
  });
  document.addEventListener('DOMContentLoaded', () => {
    apply();
    document.getElementById('theme-toggle').addEventListener('click', () => {
      preference = document.documentElement.dataset.theme === 'dark' ? 'light' : 'dark';
      try { localStorage.setItem(key, preference); } catch (_) { /* Session choice still works. */ }
      apply();
    });
  });
})();
