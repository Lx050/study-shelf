(() => {
  const subjects = new Set(["marxism", "mao-gai", "moral-cultivation", "modern-chinese-history"]);
  for (const c of window.shelfCatalog.courses) {
    if (c.id === 'xigai') {
      c.overview = 'guide.html?v=xg-1231#overview';
      c.sprint = 'guide.html?v=xg-1231#rush';
      c.searchTopics = ["习概","xigai","思政","教材原文","教材截图","习近平新时代中国特色社会主义思想概论","30分钟冲刺","考前背诵","判断","填空","单选","多选","简答","论述","模拟题","两个结合","两个确立","两个维护","六个必须坚持","社会主要矛盾","中国式现代化","全面领导","人民至上","以人民为中心","改革开放","高质量发展","新发展理念","教育","科技","人才","全过程人民民主","依法治国","文化自信","民生","生态文明","美丽中国","两山","国家安全","外交","人类命运共同体","从严治党","自我革命","强军目标","军队","一国两制","祖国统一","课堂重点","课后题","AI","短剧","长征精神","30 分钟冲刺 · 18 个单元 · 105 张考点卡 · 160 道练习题","习概重点与六类题型自测","105 个考点 · 160 道练习题","零基础入门","看懂题干，跟着例题学作答","完整讲义","18 个单元 · 105 张考点卡","考前自测","6 种题型 · 160 道练习题","最后一课","期末复习指导","五大关系","五对关系","中华民族共同体","全人类共同价值","四个与共","教材原图","模拟考场",["习概课程首页","guide.html?v=xg-1231#overview"],["最后一课","guide.html?v=xg-1231#final"],["关系辨析 · 五大关系","guide.html?v=xg-1231#relations"],["五对关系 · 国家安全","guide.html?v=xg-1231#unit/13/639"],["全人类共同价值","guide.html?v=xg-1231#unit/16/638"],["四套模拟卷","guide.html?v=xg-1231#papers"],["教材查读","guide.html?v=xg-1231#book"],["易混概念","guide.html?v=xg-1231#compare"],["背诵卡","guide.html?v=xg-1231#memory"],["大题专项","guide.html?v=xg-1231#test/hot"],["以人民为中心","guide.html?v=xg-1231#unit/4"],["生态文明","guide.html?v=xg-1231#unit/12"],["全面从严治党","guide.html?v=xg-1231#unit/17"],["错题本","guide.html?v=xg-1231#wrong"],["课堂重点","guide.html?v=xg-1231#class"],["简答重点","guide.html?v=xg-1231#short"],["论述示范","guide.html?v=xg-1231#essays"],["新时代强军目标","guide.html?v=xg-1231#unit/14"],["一国两制","guide.html?v=xg-1231#unit/15"],["25 分钟小卷","guide.html?v=xg-1231#test/mock"]];
      continue;
    }
    if (!subjects.has(c.id)) continue;
    const base = '../core-review/#' + c.id + '/';
    c.overview = base + 'overview';
    c.sprint = base + 'rush';
  }
})();
