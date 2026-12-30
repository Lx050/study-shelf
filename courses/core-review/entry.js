(() => {
  const subjects = new Set(["marxism", "mao-gai", "moral-cultivation", "modern-chinese-history", "xigai"]);
  for (const c of window.shelfCatalog.courses) {
    if (!subjects.has(c.id)) continue;
    const base = '../core-review/#' + c.id + '/';
    c.overview = base + 'overview';
    c.sprint = base + 'rush';
  }
})();
