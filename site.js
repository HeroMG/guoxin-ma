// Guoxin Ma — personal homepage interactions
(() => {
  // ---- theme & language toggles ----
  const root = document.documentElement;
  const toggle = document.getElementById('themeToggle');
  const syncToggle = () => {
    if (toggle) toggle.setAttribute('aria-pressed', String(root.dataset.theme === 'dark'));
  };
  if (toggle) {
    toggle.addEventListener('click', () => {
      root.dataset.theme = root.dataset.theme === 'dark' ? 'light' : 'dark';
      try { localStorage.setItem('theme', root.dataset.theme); } catch (e) {}
      syncToggle();
    });
    syncToggle();
  }

  const TITLES = {
    en: 'Guoxin Ma · Generative Retrieval & Efficient LLMs',
    zh: '马国鑫 · 生成式检索与高效大模型',
  };
  const langToggle = document.getElementById('langToggle');
  const applyLang = (lang, persist) => {
    const next = lang === 'zh' ? 'zh' : 'en';
    root.dataset.lang = next;
    root.lang = next === 'zh' ? 'zh-CN' : 'en';
    document.title = TITLES[next];
    document.querySelector('.brand').setAttribute('aria-label', next === 'zh' ? '马国鑫 · 首页' : 'Guoxin Ma · Home');
    toggle.setAttribute('aria-label', next === 'zh' ? '切换深色模式' : 'Toggle dark mode');
    document.querySelector('.pub-tabs').setAttribute('aria-label', next === 'zh' ? '筛选论文' : 'Filter papers');
    if (persist) {
      try { localStorage.setItem('lang', next); } catch (e) {}
    }
    if (langToggle) {
      langToggle.setAttribute('aria-pressed', String(next === 'zh'));
      langToggle.setAttribute('aria-label', next === 'zh' ? 'Switch to English' : '切换为中文');
    }
  };
  if (langToggle) {
    langToggle.addEventListener('click', () => {
      applyLang(root.dataset.lang === 'zh' ? 'en' : 'zh', true);
    });
  }
  applyLang(root.dataset.lang || 'en', false);

  // ---- publication filter tabs ----
  const tabs = [...document.querySelectorAll('.pub-tab')];
  const rows = [...document.querySelectorAll('.pub-row')];
  const groups = [...document.querySelectorAll('.pub-group')];
  const applyFilter = (mode) => {
    rows.forEach((row) => {
      row.hidden = mode === 'first' && row.dataset.first !== '1';
    });
    groups.forEach((group) => {
      group.hidden = ![...group.querySelectorAll('.pub-row')].some((row) => !row.hidden);
    });
    tabs.forEach((tab) => tab.setAttribute('aria-pressed', String(tab.dataset.filter === mode)));
  };
  tabs.forEach((tab) => tab.addEventListener('click', () => applyFilter(tab.dataset.filter)));
  const revealPaper = (hash) => {
    const target = rows.find(row => '#' + row.id === hash);
    if (target?.hidden) {
      applyFilter('all');
      target.scrollIntoView();
    }
  };
  applyFilter('all');
  revealPaper(location.hash);
  window.addEventListener('hashchange', () => revealPaper(location.hash));
  document.querySelector('[data-show-all]').addEventListener('click', () => applyFilter('all'));
  document.querySelectorAll('.research-links a').forEach(link => {
    link.addEventListener('click', () => revealPaper(link.hash));
  });

  // ---- dialogs: WeChat QR and figure lightbox ----
  const closeOnBackdrop = (dialog) => {
    dialog.addEventListener('click', (e) => {
      const r = dialog.getBoundingClientRect();
      const inside = e.clientX >= r.left && e.clientX <= r.right && e.clientY >= r.top && e.clientY <= r.bottom;
      if (!inside) dialog.close();
    });
    dialog.querySelectorAll('.dialog-close').forEach((b) => b.addEventListener('click', () => dialog.close()));
  };
  document.querySelectorAll('dialog').forEach(closeOnBackdrop);

  document.querySelectorAll('[data-dialog]').forEach((link) => {
    const dialog = document.getElementById(link.dataset.dialog);
    if (!dialog || typeof dialog.showModal !== 'function') return; // falls back to opening the image
    link.addEventListener('click', (e) => { e.preventDefault(); dialog.showModal(); });
  });

  const lightbox = document.getElementById('lightbox');
  if (lightbox && typeof lightbox.showModal === 'function') {
    const img = lightbox.querySelector('img');
    img.addEventListener('click', () => lightbox.close());
    document.querySelectorAll('[data-lightbox]').forEach((btn) => {
      btn.addEventListener('click', () => {
        img.src = btn.dataset.lightbox;
        img.alt = btn.querySelector('img')?.alt || '';
        lightbox.showModal();
      });
    });
  }

  // ---- highlight the current section in the nav ----
  const navLinks = [...document.querySelectorAll('.nav a[data-nav]')];
  const sections = navLinks.map((a) => document.getElementById(a.dataset.nav)).filter(Boolean);
  if (sections.length) {
    const setCurrent = () => {
      const y = window.scrollY + 140;
      let current = sections[0];
      sections.forEach((s) => { if (s.offsetTop <= y) current = s; });
      if (window.scrollY + innerHeight >= document.documentElement.scrollHeight - 2) {
        current = sections[sections.length - 1];
      }
      navLinks.forEach((a) => a.setAttribute('aria-current', String(a.dataset.nav === current.id)));
    };
    window.addEventListener('scroll', setCurrent, { passive: true });
    new ResizeObserver(setCurrent).observe(document.body);
    setCurrent();
  }

  // ---- a missing figure should not leave a broken-image icon ----
  document.querySelectorAll('.pub-figure img').forEach((img) => {
    img.addEventListener('error', () => { img.closest('.pub-figure').hidden = true; });
  });
})();
