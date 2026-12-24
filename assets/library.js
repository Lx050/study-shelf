(() => {
  const $ = (selector, root = document) => root.querySelector(selector);
  const $$ = (selector, root = document) => [...root.querySelectorAll(selector)];

  const search = $('#resource-search');
  if (search) {
    const items = $$('[data-resource]');
    const featuredList = $('.featured-resource-list');
    const count = $('#resource-visible-count');
    const empty = $('.resource-empty');
    const update = () => {
      const query = search.value.trim().toLowerCase();
      let visible = 0;
      items.forEach(item => {
        const show = !query || item.dataset.resource.toLowerCase().includes(query);
        item.hidden = !show;
        if (show) visible += 1;
      });
      const allResources = $('#all-resources');
      if (allResources && query) allResources.open = true;
      const toggle = $('[data-expand-resources]');
      if (toggle && allResources) {
        toggle.textContent = allResources.open ? '收起完整资料清单' : '展开完整资料清单';
      }
      if (featuredList) featuredList.hidden = Boolean(query);
      if (count) count.textContent = `${visible} / ${items.length} 份`;
      if (empty) empty.style.display = visible ? 'none' : 'block';
    };
    // The shelf links to the matching row inside this guide, never to a download.
    const resource = new URLSearchParams(location.search).get('resource');
    if (resource) search.value = resource;
    search.addEventListener('input', update);
    update();
  }

  $$('[data-expand-resources]').forEach(button => {
    button.addEventListener('click', () => {
      const details = $('#all-resources');
      if (!details) return;
      details.open = !details.open;
      button.textContent = details.open ? '收起完整资料清单' : '展开完整资料清单';
    });
  });

  $$('[data-print]').forEach(button => button.addEventListener('click', () => window.print()));

  const course = document.body.dataset.course;
  const checks = $$('[data-check]');
  if (course && checks.length) {
    const revision = document.body.dataset.practiceRevision;
    const key = `study-shelf:${course}:practice` + (revision ? ':' + revision : '');
    let saved = [];
    try {
      const value = JSON.parse(localStorage.getItem(key) || '[]');
      if (Array.isArray(value)) saved = value;
    } catch (_) {}
    const label = $('#practice-complete');
    const fill = $('.progress-fill');
    const update = () => {
      const complete = checks.filter(item => item.checked).length;
      checks.forEach(item => item.closest('.practice-item')?.classList.toggle('done', item.checked));
      if (label) label.textContent = `${complete} / ${checks.length} 项完成`;
      if (fill) fill.style.width = `${complete / checks.length * 100}%`;
      try { localStorage.setItem(key, JSON.stringify(checks.map(item => item.checked))); } catch (_) {}
    };
    checks.forEach((item, index) => {
      item.checked = saved[index] === true;
      item.addEventListener('change', update);
    });
    const reset = $('#practice-reset');
    if (reset) reset.addEventListener('click', () => {
      if (!window.confirm('只清除本科目的自测勾选，确定继续吗？')) return;
      checks.forEach(item => { item.checked = false; });
      update();
    });
    update();
  }
})();
