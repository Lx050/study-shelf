(() => {
  'use strict';
  const $ = (q, root=document)=>root.querySelector(q);
  const $$ = (q, root=document)=>Array.from(root.querySelectorAll(q));
  const pages = new Map($$('main[data-page]').map(x=>[x.id,x]));
  const tests = JSON.parse($('#testdata').textContent);
  const prefix = 'study-shelf:exam:1:'+document.body.dataset.course+':';
  const cache = new Map();
  function read(key,fallback) {
    if (cache.has(key)) return cache.get(key);
    try {return JSON.parse(localStorage.getItem(prefix+key)) ?? fallback;} catch {return fallback;}
  }
  function write(key,value) {
    cache.set(key,value);
    try {localStorage.setItem(prefix+key,JSON.stringify(value));} catch {}
  }
  const esc = val=>String(val).replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;');
  const letter = k=>' ABC'[k];
  const title = $('.cn-brand strong').textContent;
  const all = tests.map((t,i)=>i+1);
  const scores=read('scores',{});
  // The old six classroom examples are still available under the book questions.
  // Keep their drafts and old marks, without pre-answering six different questions.
  if (document.querySelector('.paper[data-edition]') && !read('bookV3',false)) {
    const previous={};
    for(let i=19;i<=24;i++)if(scores[i]){previous[i]=scores[i];delete scores[i];}
    write('exampleMarks',previous);
    write('scores',scores);
    write('bookV3',true);
  }
  const correct = i=>scores[i]===+tests[i-1][5];
  const done = ()=>all.filter(correct).length;
  const wrong = ()=>all.filter(i=>scores[i] && !correct(i));
  const summary = ()=>`已答 ${all.filter(i=>scores[i]).length} / ${all.length}　答对 ${done()}　待重练 ${wrong().length}`;
  let current='', lastTop={}, origin={}, currentNum={}, attempts={}, order=[];
  try {history.scrollRestoration='manual';} catch {}
  const scrolling = to=>window.scrollTo({top:to,behavior:'instant'});
  function displayTest(el,i) {
    const [name,prompt,...values]=tests[i-1];
    const selected=attempts[i]?0:scores[i], good=correct(i);
    el.dataset.test=i;
    el.innerHTML=`<h3>${esc(prompt)}</h3><div class="options">${values.slice(0,3).map((x,n)=>`<button data-choice="${n+1}" ${selected?'disabled':''} class="${selected?(n+1===+values[3]?'good':n+1===selected?'bad':''):''}"><b>${letter(n+1)}</b> ${esc(x)}</button>`).join('')}</div><div aria-live="polite">${selected?`<div class="${good?'hint':'warn'}"><b>${good?'答对了':'再想一步'}　正确选项 ${letter(+values[3])}</b><p>${esc(values[4])}</p><button class="act" data-retry>再答一次</button></div>`:''}</div>`;
  }
  function practice(view,idx) {
    const root=$('.quizbody',view);
    if (view.id==='wrong' && !order.length) {
      root.innerHTML=`<div class="sheet"><h2>当前没有待重练的题</h2><p>${esc(summary())}</p><a class="act primary" href="#quiz">去闭卷小测</a><a class="act" href="#tasks">回看精讲</a></div>`;
      return;
    }
    const seq=view.id==='wrong'?order:all;
    const i=seq.includes(idx)?idx:seq.find(n=>!scores[n])||seq[0];
    currentNum[view.id]=i;
    if(view.id==='wrong' && !correct(i)) attempts[i]=true;
    if(view.id==='quiz') write('quizNum',i);
    write('last',view.id);
    root.innerHTML=`<div class="progress"></div><article class="sheet"><small>第 ${seq.indexOf(i)+1} / ${seq.length} 题 · 单选</small><div class="spot"></div><a class="jump" href="#q${i}">回看这题的完整推导 ›</a></article>
    <div class="pair"><button class="act" data-move="-1" ${i===seq[0]?'disabled':''}>‹ 上一题</button>${view.id==='quiz'?'<a href="#wrong" class="act">错题重练</a>':'<a class="act" href="#quiz">全部小测</a>'}${i===seq.at(-1)?'<button class="act primary" data-finish>查看结果</button>':'<button class="act primary" data-move="1">下一题 ›</button>'}</div>
    <div class="sheet"><h2>答题卡</h2><small>✓ 已答对　× 待重练　空白为未答</small><div class="palette">${seq.map(j=>`<button data-num="${j}" aria-current="${i===j}">${j}</button>`).join('')}</div></div>`;
    displayTest($('.spot',root),i);
    repaint();
  }
  function repaint(){
    $$('.progress').forEach(el=>{el.innerHTML=`<b>${summary()}</b><progress max="${all.length}" value="${done()}"></progress>`;});
    $$('.palette [data-num], [data-row]').forEach(el=>{
      const i=+(el.dataset.num||el.dataset.row);
      const sign=correct(i)?'✓':scores[i]?'×':'';
      if(el.dataset.num) {el.textContent=i+' '+sign;el.className=correct(i)?'good':scores[i]?'bad':'';}
      else $('em',el).textContent=sign||'›';
    });
    const last=read('last','');
    $('#resume-card').hidden=!pages.has(last) || last==='overview';
    if(pages.has(last) && last!=='overview'){
      $('#resume-link').href='#'+last;
      $('#resume-title').textContent=$('h1',pages.get(last)).textContent+' · '+summary();
    }
  }
  function initWork(el){
    if(!el.hasChildNodes()) window.examLab(el);
  }
  const listPages=['rush','past','cards','quiz','wrong','tasks','sources','labs','start','class','homework','oral','mock','audit','plan','book','sample-a','sample-b',
    ...Array.from(pages.keys()).filter(key=>key.startsWith('chapter-'))];
  function route(first=false) {
    const id=pages.has(location.hash.slice(1))?location.hash.slice(1):'overview';
    const old=current, view=pages.get(id), q=/^q\d+$/.test(id);
    pages.get(old||'overview').hidden=true;
    if((q||id.startsWith('lab-')) && old!==id) {
      const from=listPages.includes(old)?old:origin[old];
      if(from) origin[id]=from; else delete origin[id];
    }
    current=id;
    view.hidden=false;
    const back=$('.return',view);
    if(back) {
      if(!back.dataset.initial) {back.dataset.initial=back.hash;back.dataset.caption=back.textContent;}
      back.href=origin[id]?'#'+origin[id]:back.dataset.initial;
      back.textContent=origin[id]?'‹ 返回'+pages.get(origin[id]).dataset.page:back.dataset.caption;
      back.nextElementSibling.hidden=back.hash==='#overview';
    }
    $('.portal-current').textContent=view.dataset.page;
    document.title=title+' · '+view.dataset.page;
    if(q) {
      const i=+id.slice(1);
      displayTest($('[data-test]',view),i);
      if(old==='quiz'||old==='wrong') $('.proof',view).open=true;
    }
    if(id==='wrong' && (!/^q\d+$/.test(old) || !order.length)) {order=wrong();currentNum.wrong=order[0];}
    if(id==='quiz'||id==='wrong') practice(view,currentNum[id]||read('quizNum',1));
    if(q||id.startsWith('lab-')||id==='start'||id==='rush'||id==='past'||['oral','mock','plan','homework'].includes(id)||id==='class'||id.startsWith('sample-')||id.startsWith('chapter-')) write('last',id);
    $$('[data-lab]',view).filter(x=>!x.closest('details:not([open])')).forEach(initWork);
    repaint();
    if(!first) view.focus({preventScroll:true});
    const restore=(/^q\d+$/.test(old)||old.startsWith('lab-')) && listPages.includes(id);
    scrolling(restore?lastTop[id]||0:0);
  }
  document.addEventListener('click',ev=>{
    const a=ev.target.closest('a');
    if(a && a.getAttribute('href')?.startsWith('#')) {
      lastTop[current]=scrollY;
      if(a.hash===location.hash) {ev.preventDefault();scrolling(0);}
    }
    const btn=ev.target.closest('button');
    if(!btn||btn.disabled) return;
    const box=btn.closest('[data-test]'), view=pages.get(current);
    if(box) {
      const i=+box.dataset.test;
      if(btn.hasAttribute('data-retry')) attempts[i]=true;
      if(btn.dataset.choice) {
        scores[i]=+btn.dataset.choice;
        delete attempts[i];
        write('scores',scores);
      }
      displayTest(box,i);
      repaint();
      if(btn.hasAttribute('data-retry'))box.scrollIntoView({block:'nearest'});
      return;
    }
    const seq=current==='wrong'?order:all;
    if(btn.hasAttribute('data-continue')) {
      currentNum.quiz=+btn.dataset.continue;
      if(current==='quiz')practice(view,currentNum.quiz);else location.hash='quiz';
      scrolling(0);return;
    }
    if(btn.dataset.num || btn.dataset.move){
      const next=btn.dataset.num?+btn.dataset.num:seq[seq.indexOf(currentNum[current])+(+btn.dataset.move)];
      practice(view,next);scrolling(0);
    }
    if(btn.hasAttribute('data-finish')) {
      const other=all.find(i=>!scores[i]);
      $('.quizbody',view).innerHTML=`<div class="sheet"><h2>本课答题记录</h2><p>${summary()}</p>${other?`<button class="act primary" data-continue="${other}">继续未答题</button>`:''}${wrong().length?'<button class="act" data-again>再练错题</button>':''}<a href="#past" class="act">按卷补强</a><button class="act" data-startover>重新测一轮</button></div>`;
      scrolling(0);
    }
    if(btn.hasAttribute('data-again')){
      order=wrong();currentNum.wrong=order[0];
      if(current==='wrong')practice(view,order[0]);else location.hash='wrong';
    }
    if(btn.hasAttribute('data-startover') && confirm('重新测一轮会清空本课的单选和错题记录，保留草稿。继续吗？')){
      all.forEach(i=>delete scores[i]); attempts={};write('scores',scores);currentNum.quiz=1;write('quizNum',1);
      if(current==='quiz')practice(view,1);else location.hash='quiz';
    }
  });
  $$('[data-note]').forEach(el=>{
    const key='draft'+el.dataset.note;
    el.value=read(key,'');
    el.addEventListener('input',()=>write(key,el.value));
  });
  $$('details').forEach(el=>el.addEventListener('toggle',()=>{
    if(el.open) $$('[data-lab]',el).forEach(initWork);
  }));
  const normal=s=>s.normalize('NFKC').trim().toLowerCase().replace(/[\s_]/g,'').replace(/波德/g,'伯德').replace(/routh/g,'劳斯').replace(/bode/g,'伯德');
  $('#find').addEventListener('input',ev=>{
    let n=0;
    $$('#cards .sheet').forEach(el=>{
      el.hidden=!normal(el.textContent).includes(normal(ev.target.value));
      if(!el.hidden)n++;
    });
    $('#matches').textContent=n?'找到 '+n+' 项':'未匹配到内容，试试更短的关键词。';
  });
  addEventListener('hashchange',()=>route());
  addEventListener('pageshow',ev=>{if(ev.persisted)repaint();});
  route(true);
})();
