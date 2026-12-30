// One self-contained course card loaded between catalog.js and the shelf renderer.
// A generated catalog entry, if added later, takes precedence.
(() => {
  const catalog = window.shelfCatalog;
  const id = 'china-history-ii';
  if (!catalog?.subjects?.general || catalog.courses.some(c => c.id === id)) return;
  catalog.courses.push({
    id, title: '中国通史Ⅱ（晚清）', kind: 'course', groups: ['general'], count: 0,
    overview: 'index.html', sprint: 'index.html#rush', cover: 'cover.webp',
    aliases: [
      '中国通史II', '中国通史2', '中国通史二', '晚清史', '中国近代史', '近代史', '清史',
      '鸦片战争', '洋务运动', '康有为与戊戌变法', '义和团运动', '百日维新', '虎门销烟',
      '太平天国运动', '边疆危机与中法战争', '中日甲午战争', '清末新政与预备立宪',
      '林则徐', '魏源', '李鸿章', '曾国藩', '梁启超', '奕訢', '东南互保', '同文馆',
      '南京条约', '天津条约', '北京条约', '辛丑条约', '马关条约', '晚清条约对照',
      '晚清史料辨析', '晚清闭卷复习', '晚清名词解释', '晚清材料题', '晚清简答题',
      '晚清论述题', '晚清学术史', '中国通史模拟卷'
    ]
  });
  if (!catalog.first.includes(id)) catalog.first.splice(6, 0, id);
})();
