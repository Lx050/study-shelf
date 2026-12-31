(() => {
  'use strict';
  const catalog = window.shelfCatalog;
  if (!catalog?.courses?.length) return;
  const $ = id => document.getElementById(id);
  const labels = {course:'精编课程', outline:'精编提纲', framework:'知识框架', reading:'资料导读'};
  const icons = {
    search:'M20.5 20.5 16 16M18 10.5a7.5 7.5 0 1 1-15 0 7.5 7.5 0 1 1 15 0',
    close:'m6 6 12 12M18 6 6 18', external:'M6 18 18 6M7 6h11v11', arrow:'M3 12h17m-6-6 6 6-6 6',
    down:'m6 9 6 6 6-6', left:'m15 6-6 6 6 6', right:'m9 6 6 6-6 6',
    timer:'M20 13.5a8 8 0 1 1-16 0 8 8 0 1 1 16 0M10 2h4m-2 0v3m6 2 2-2m-8 4v5l3 1',
    recent:'M3 11a9 9 0 1 1 2 7M3 4v7h6m3-4v6l3 2',
    grid:'M3 3h7v7H3zM14 3h7v7h-7zM3 14h7v7H3zM14 14h7v7h-7z',
    list:'M4 5h1m4 0h12M4 12h1m4 0h12M4 19h1m4 0h12',
    category:'M4 5h16M6 12h12M9 19h6', sort:'M8 4v16m-4-4 4 4 4-4m0-11h9m-9 5h6m-4 5h2',
    book:'M12 6Q7 3 2 5v14q5-2 10 1 5-3 10-1V5q-5-2-10 1v14',
    file:'M5 2h9l5 5v15H5zM14 2v6h5M9 12h6m-6 4h5',
    electronics:'M2 12h4l3-8 5 16 3-8h5',
    computing:'M2 4h20v13H2zM8 21h8m-4-4v4M9 8l-3 2.5L9 13m6-5 3 2.5-3 2.5',
    math:'M18 7V4H5l8 8-8 8h13v-3',
    physics:'M13 12a1 1 0 1 1-2 0 1 1 0 1 1 2 0M3 3c5-5 23 13 18 18S-2 8 3 3Zm18 0C16-2-2 16 3 21S26 8 21 3Z',
    chemistry:'M8 3h8M9 3v7L3 20q0 1 2 1h14q2 0 2-1l-6-10V3M7 14h10',
    life:'M20 3C10 5 2 6 4 15q1 4 6 4C20 19 21 9 20 3ZM3 21 15 9',
    earth:'M22 12a10 10 0 1 1-20 0 10 10 0 1 1 20 0M2 12h20M12 2q-9 10 0 20 9-10 0-20',
    engineering:'M12 2 3 7v10l9 5 9-5V7zM3 7l9 5 9-5m-9 5v10',
    business:'M4 21v-7h3v7zm7 0V9h3v12zm7 0V3h3v18z',
    politics:'M5 22V3M5 4c5-4 8 4 15 0v11c-7 4-10-4-15 0',
    languages:'M3 6h12M9 3v3m4 0q-1 8-10 12M6 9q1 4 6 6m0 6 5-12 5 12m-8-4h6',
    heritage:'M2 8 12 2l10 6H2zm3 3v7m5-7v7m4-7v7m5-7v7M2 21h20',
    general:'M4 4h7M4 4v17h16V11M9 16l1-4L20 2l3 3-10 10z'
  };
  const icon = (name, size=18) =>
    '<svg width="'+size+'" height="'+size+'" viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="'+(icons[name]||icons.book)+'"/></svg>';
  function mountIcons(root) {
    root.querySelectorAll('[data-icon]').forEach(el => {
      const name=el.dataset.icon;
      el.innerHTML=icon(name, ({down:15,external:14,search:20,sort:16,grid:17,list:17})[name]);
    });
  }
  mountIcons(document);
  mountIcons($('card').content);
  const element = (tag, value, className) => {
    const node=document.createElement(tag);
    if (value != null) node.textContent=value;
    if (className) node.className=className;
    return node;
  };
  const read = (key, fallback) => {
    try { return JSON.parse(localStorage.getItem('study-shelf:'+key)) ?? fallback; }
    catch { return fallback; }
  };
  const save = (key,value) => {
    try { localStorage.setItem('study-shelf:'+key, JSON.stringify(value)); } catch {}
  };
  const {subjects, courses, first, versions} = catalog;
  const byId=new Map(courses.map(c=>[c.id,c]));
  const options = {'':'全部课程', recent:'最近学习', ...subjects};
  const normal = value => value.normalize('NFKC').toLowerCase().replace(/[\s·_—-]+/gu,'');
  const collator = new Intl.Collator('zh-CN-u-co-pinyin',{numeric:true,sensitivity:'base'});
  const byName=(a,b)=>collator.compare(a.title,b.title)||a.id.localeCompare(b.id);
  const priority = c => {
    const i=first.indexOf(c.id);
    return i>=0 ? i : first.length+Object.keys(labels).indexOf(c.kind);
  };
  for(const c of courses) {
    c.names=[c.title,c.id,...c.aliases].map(normal);
    c.tags=[labels[c.kind],...c.groups.map(k=>subjects[k])].map(normal);
    c.priority=priority(c);
  }
  function loadRecent() {
    const last=read('recent',[]);
    return Array.isArray(last)?last.filter(id=>byId.has(id)):[];
  }
  let recent=loadRecent();
  let mode=read('layout','grid')==='list'?'list':'grid';
  const nav=new Map();
  for (const [key,name] of Object.entries(options)) {
    const count=element('span');
    const button=element('button');
    button.innerHTML=icon(key||'grid',19);
    button.append(name,count);
    $(key && key!=='recent'?'subjects':'sections').append(button);
    const choice=new Option(key?name:'全部学科', key);
    $('subject').add(choice);
    button.onclick=()=>{ $('subject').value=key; changeFilter(); };
    nav.set(key,{button,count});
  }
  const query=$('query'), box=$('courses');
  const params = new URLSearchParams(location.search);
  for(const key of ['subject','sort','kind']){
    if(Array.from($(key).options).some(o=>o.value===params.get(key))) $(key).value=params.get(key);
  }
  query.value=(params.get('q')||'').slice(0,100);
  let filesMode=params.get('tab')==='files' && !!query.value.trim();
  let page=Math.max(1,parseInt(params.get('page'),10)||1);
  function syncUrl() {
    const url=new URL(location.href);
    const state={subject:$('subject').value, kind:$('kind').value, sort:$('sort').value,
      q:query.value.trim(), tab:filesMode?'files':'', page:page>1?String(page):''};
    for(const [key,value] of Object.entries(state)) {
      if(value) url.searchParams.set(key,value); else url.searchParams.delete(key);
    }
    if(url.href!==location.href) {
      try { history.replaceState(history.state,'',url); } catch {}
    }
  }

  // Classic scripts work over both GitHub Pages and file://. Fetch only on search.
  window.shelfSearch=Object.create(null);
  const pending=new Map(), details=new Map();
  function indexSubject(key) {
    if (pending.has(key)) return pending.get(key);
    const task=new Promise((resolve,reject)=>{
      const script=document.createElement('script');
      script.src='assets/search/'+key+'.js?v='+versions[key];
      script.onload=()=>{
        const rows=window.shelfSearch[key];
        if (!rows) return reject(new Error(key));
        for (const [id,row] of Object.entries(rows)) {
          const files=row.files.map(([name,folder])=>({name,folder,term:normal(name),parent:normal(folder)}));
          const topics=(byId.get(id)?.searchTopics ?? row.topics).map(t=>{
            const [name,route]=Array.isArray(t)?t:[t,null];
            return {name,route,term:normal(name)};
          });
          details.set(id,{topics,files});
        }
        delete window.shelfSearch[key];
        resolve();
      };
      script.onerror=()=>reject(new Error(key));
      document.head.append(script);
    });
    pending.set(key,task);
    task.catch(()=>pending.delete(key));
    return task;
  }
  // Short English abbreviations are words. For example, OS must not match biostatistics.
  function contains(text,term) {
    if(!/^[a-z]{1,2}$/.test(term)) return text.includes(term);
    return text.split(/[^a-z]+/).includes(term);
  }
  function matches(fields,term) {
    return fields.some(field=>!(field.includes('学院') && term.endsWith('学')) && contains(field,term));
  }
  function fileMatches(file,word) {
    if(contains(file.term,word)) return true;
    if(!contains(file.parent,word)) return false;
    // A mixed folder is not evidence that a particular paper is a midterm or a final.
    if(word==='期中'||word==='期末') {
      const opposite=word==='期中'?'期末':'期中';
      return !file.parent.includes(opposite) && !file.term.includes(opposite);
    }
    return true;
  }
  function search(candidates,words) {
    const rows=[], files=[];
    for (const c of candidates) {
      if(!words.length) { rows.push({c,score:0}); continue; }
      const detail=details.get(c.id);
      let score=0;
      const remaining=[];
      for(const word of words){
        if(c.names[0]===word) score+=100;
        else if(c.names.includes(word)) score+=85;
        else if(contains(c.names[0],word)) score+=65;
        else if(matches(c.names,word)) score+=45;
        else if(matches(c.tags,word)) score+=30;
        else remaining.push(word);
      }
      let bestFile, bestRank=-1;
      for(const file of detail?.files||[]) {
        if(!remaining.every(w=>fileMatches(file,w))) continue;
        const rank=words.reduce((total,w)=>total+(file.term===w?100:contains(file.term,w)?6:0),0);
        if(rank>bestRank) { bestFile=file; bestRank=rank; }
        files.push({c,file,score:score+rank});
      }
      let hit;
      if(remaining.length) {
        const topics=detail?.topics||[];
        const related=topics.filter(t=>remaining.every(w=>contains(t.term,w)));
        hit=related.find(t=>t.route)||related[0];
        if(hit) score+=20;
        else if(bestFile) { hit=bestFile; score+=bestRank>0?10:5; }
        else if(!remaining.every(w=>topics.some(t=>contains(t.term,w)))) continue;
      }
      rows.push({c,score,hit});
    }
    function compare(a,b) {
      switch ($('sort').value) {
        case 'name': return byName(a.c,b.c) || b.score-a.score;
        case 'files': return b.c.count-a.c.count || b.score-a.score || byName(a.c,b.c);
        case 'recent': {
          const diff=(recent.indexOf(a.c.id)+1||Infinity)-(recent.indexOf(b.c.id)+1||Infinity);
          if(diff) return diff;
          break;
        }
      }
      if($('subject').value==='recent' && !$('sort').value && !words.length)
        return recent.indexOf(a.c.id)-recent.indexOf(b.c.id);
      return b.score-a.score || a.c.priority-b.c.priority || byName(a.c,b.c);
    }
    return {rows:rows.sort(compare),files:files.sort(compare)};
  }

  const fileRoute = file=>'guide.html?resource='+encodeURIComponent((file.name+' '+file.folder).trim())+'#resources';
  function link(node,c,route,label) {
    node.href='courses/'+c.id+'/'+route;
    node.dataset.course=c.id;
    node.setAttribute('aria-label',label);
  }
  function card({c,hit}) {
    const article=$('card').content.firstElementChild.cloneNode(true);
    const label=subjects[c.groups[0]]+' · '+labels[c.kind];
    article.querySelector('p').textContent=label+($('sort').value==='files'?' · '+c.count+' 份原资料':'');
    article.querySelector('h2').textContent=c.title;
    article.classList.toggle('long',c.title.length>8);
    if(window.paintShelfCover) window.paintShelfCover(article,c,mode==='grid');
    link(article.querySelector('.rush'),c,c.sprint,c.title+' · 30 分钟急救');
    link(article.querySelector('.enter'),c,c.overview,c.title+' · 进入课程');
    if(hit) {
      const isFile='folder' in hit;
      const route=isFile?fileRoute(hit):hit.route || (c.count?'guide.html#framework':c.overview);
      const match=element('a',null,'match');
      const name=(isFile?'资料 · ':'考点 · ')+hit.name;
      link(match,c,route,c.title+' · '+name);
      match.title=name;
      match.innerHTML=icon(isFile?'file':'book',16);
      match.append(element('span',name));
      article.querySelector('.actions').before(match);
    }
    return article;
  }
  function documentRow({c,file}) {
    const node=element('a',null,'doc'), copy=element('div');
    link(node,c,fileRoute(file),c.title+' · 定位资料 '+file.name);
    node.innerHTML=icon('file',22);
    copy.append(element('b',file.name),element('span',[c.title,file.folder].filter(Boolean).join(' · ')));
    node.append(copy);
    node.insertAdjacentHTML('beforeend',icon('arrow'));
    return node;
  }
  function paginate(max) {
    const pages=$('pages');
    pages.replaceChildren();
    if(max<=1) return;
    function button(n,dir) {
      const b=element('button',n);
      if(dir) b.innerHTML=icon(dir);
      b.setAttribute('aria-label',dir?(dir==='left'?'上一页':'下一页'):'第 '+n+' 页');
      if(n===page) b.setAttribute('aria-current','page');
      b.disabled=n<1||n>max;
      b.onclick=()=>{
        page=n; render(); window.scrollTo(0,0); $('title').focus({preventScroll:true});
      };
      pages.append(b);
    }
    button(page-1,'left');
    for(let n=1;n<=max;n++){
      if(n===1||n===max||Math.abs(n-page)<=1) button(n);
      else if(n===2||n===max-1) pages.append(element('span','…'));
    }
    button(page+1,'right');
  }
  let request=0, delay, lastRows=[];
  function render() {
    const subject=$('subject').value, kind=$('kind').value;
    const words=query.value.trim().split(/\s+/).map(normal).filter(Boolean);
    const scope=c=>!subject || (subject==='recent'?recent.includes(c.id):c.groups.includes(subject));
    const candidates=courses.filter(c=>scope(c)&&(!kind||c.kind===kind));
    const needed=words.length?[...new Set(candidates.filter(c=>!details.has(c.id)).map(c=>c.groups[0]))]:[];
    const token=++request;
    clearTimeout(delay);
    const notice=$('notice');
    notice.hidden=true;
    function show(loading,failed) {
      const {rows,files}=search(candidates,words);
      if(!words.length) filesMode=false;
      const shown=filesMode?files:rows;
      const step=filesMode?20:12;
      const totalPages=Math.ceil(shown.length/step);
      if(!loading) page=Math.max(1,Math.min(page,totalPages));
      lastRows=shown;
      $('clear').hidden=!query.value;
      $('hint').hidden=!!query.value;
      $('title').textContent=options[subject];
      $('total').textContent=shown.length+(filesMode?' 份':' 门');
      const resourceCount=words.length ? files.length : candidates.reduce((n,c)=>n+c.count,0);
      $('live').textContent=loading?'正在搜索':('找到 '+rows.length+' 门课程，'+resourceCount+' 份资料');
      $('sort').options[0].textContent=words.length?'相关优先':'默认排序';
      $('result-tools').hidden=!words.length;
      $('matches').textContent='课程 '+rows.length;
      $('documents').textContent='资料 '+files.length;
      $('matches').setAttribute('aria-pressed',String(!filesMode));
      $('documents').setAttribute('aria-pressed',String(filesMode));
      for(const id of ['subject','sort','kind']) $(id).parentNode.classList.toggle('active',!!$(id).value);
      for (const [key,{button,count}] of nav) {
        button.setAttribute('aria-pressed',String(subject===key));
        count.textContent=key==='recent'?recent.length:key?courses.filter(c=>c.groups.includes(key)).length:courses.length;
      }
      for(const key of ['grid','list']){
        $(key).setAttribute('aria-pressed',String(mode===key));
        $(key).disabled=filesMode;
      }
      $('grid').parentNode.style.visibility=filesMode?'hidden':'';
      box.className=filesMode?'files':mode;
      box.replaceChildren(...shown.slice((page-1)*step,page*step).map(filesMode?documentRow:card));
      $('empty').hidden=loading||!!shown.length;
      const noHistory=subject==='recent'&&!recent.length;
      $('empty').querySelector('h2').textContent=noHistory?'还没有学习记录':filesMode?'没有匹配的资料':'没有匹配的课程';
      $('empty').querySelector('p').textContent=noHistory?'打开课程或急救路线后，记录会保存在这台设备上。':
        failed?'部分搜索索引加载失败，请重试。':'试试课程简称、其他关键词，或放宽筛选条件。';
      paginate(totalPages);
      syncUrl();
    }
    if(!needed.length) return show(false,false);
    show(true,false);
    delay=setTimeout(async()=>{
      notice.textContent='正在检索知识点和资料名…';
      notice.hidden=false;
      const results=await Promise.allSettled(needed.map(indexSubject));
      if(request!==token) return;
      const failed=results.some(r=>r.status==='rejected');
      if(failed) {
        notice.textContent='部分学科索引未加载，搜索结果可能不完整。';
        const retry=element('button','重新加载');
        retry.onclick=render;
        notice.append(retry);
      } else notice.hidden=true;
      show(false,failed);
    },160);
  }
  function changeFilter() {
    page=1;
    render();
    window.scrollTo(0,0);
  }
  for(const id of ['subject','sort','kind']) $(id).onchange=changeFilter;
  for(const key of ['grid','list']) $(key).onclick=()=>{
    mode=key; save('layout',key); render();
  };
  $('matches').onclick=()=>{filesMode=false; changeFilter();};
  $('documents').onclick=()=>{filesMode=true; changeFilter();};
  $('reset').onclick=$('restore').onclick=()=>{
    for(const id of ['subject','sort','kind','query']) $(id).value='';
    changeFilter();
  };
  $('clear').onclick=()=>{ query.value=''; changeFilter(); query.focus(); };
  query.addEventListener('input',e=>{ if(!e.isComposing) changeFilter(); });
  query.addEventListener('compositionend',changeFilter);
  query.onkeydown=e=>{
    if(e.isComposing) return;
    if(e.key==='Enter' && query.value.trim() && lastRows.length===1) {
      e.preventDefault();
      box.querySelector(filesMode?'.doc':'.enter')?.click();
    }
    if(e.key==='Escape'){ e.preventDefault(); $('clear').click(); }
  };
  document.addEventListener('keydown',e=>{
    if(e.key==='/' && !e.ctrlKey && !e.altKey && !e.metaKey && !e.isComposing && e.target!==query){
      e.preventDefault(); query.focus(); query.select();
    }
  });
  function remember(e) {
    const id=e.target.closest('a[data-course]')?.dataset.course;
    if(!id || e.button>1) return;
    recent=[id,...loadRecent().filter(k=>k!==id)].slice(0,50);
    save('recent',recent);
    nav.get('recent').count.textContent=recent.length;
  }
  box.addEventListener('click',remember);
  box.addEventListener('auxclick',remember);
  window.addEventListener('pageshow',event=>{
    if(event.persisted){ recent=loadRecent(); render(); }
  });
  window.addEventListener('storage',e=>{
    if(e.key==='study-shelf:recent'){ recent=loadRecent(); render(); }
  });
  $('summary').textContent=courses.length+' 门课程 · '+catalog.resources.toLocaleString('en-US')+' 份原资料';
  render();
  $('unavailable').hidden=true;
  $('workspace').hidden=false;
})();
