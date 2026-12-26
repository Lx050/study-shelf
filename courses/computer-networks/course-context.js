/* Local course only. A shared return ticket preserves the actual origin of a
 * reading detour, not an arbitrary "home". No study data is sent anywhere. */
(() => {
  'use strict';
  const PREFIX = 'cn.context.v1.', PORTAL = 'index.html#overview';
  const root = new URL('./', location.href);
  const scope = u => u.origin === root.origin && u.pathname.startsWith(root.pathname) &&
      /^(?:index|guide|homework|practice|past-exams|protocol-lab|source-audit)\.html$/.test(u.pathname.slice(root.pathname.length));
  const read = key => {try{return JSON.parse(sessionStorage.getItem(key)||'null')}catch(e){return null}};
  function write(key,value){try{sessionStorage.setItem(key,JSON.stringify(value));return true}catch(e){return false}}
  function urlWithout(key){const u=new URL(location.href);u.searchParams.delete(key);return u;}
  const ticket = new URL(location.href).searchParams.get('cnctx');
  const context = ticket && read(PREFIX+ticket);
  const main = () => document.querySelector('main');
  const currentView = () => document.querySelector('main .view.visible');
  const routeName = () => {
    const v=currentView(), h=v?.querySelector('h1') || main()?.querySelector('h1');
    if(v?.id==='quiz'){
      const label=v.querySelector('.qcard .kicker')?.textContent?.match(/\d+\s*\/\s*50/);
      if(label)return '本期自测 · '+label[0];
    }
    const k=v?.querySelector('.kicker')?.textContent?.match(/[RP]\d+/);
    return (k? k[0]+' · ':'')+(h?.textContent.trim()||'课程学习');
  };
  function headingFor(a){
    const section=a?.closest('.exercise,.practice-item,.auditcard,.block,.note-card,.stage');
    if(section){
      const h=section.querySelector('h2,h3');
      if(h){
        const tag=section.id?.match(/^H\d+|^m\d+/)?.[0];
        return (tag?tag+' · ':'')+h.textContent.trim().replace(/\s+/g,' ').slice(0,95);
      }
    }
    return routeName();
  }
  function snapshot(a){
    const m=main(), details=[...m.querySelectorAll('details')],fields=[...m.querySelectorAll('input:not([type=checkbox],[type=radio],[type=file],[type=password]), select, textarea')];
    return {url: urlWithout('cnresume').href, title:headingFor(a), y:scrollY,
      details:details.map((d,i)=>d.open?i:null).filter(i=>i!==null),
      fields:fields.map((f,i)=>({i,id:f.id||'',type:f.tagName,value:String(f.value).slice(0,2000)})),
      stage: document.querySelector('#step-count')?.textContent.match(/^\d+/)?.[0]||null,
      home:window.CNFlow?.snapshot?.()||null, time:Date.now()};
  }
  function open(a, suppliedHref){
    const u=new URL(suppliedHref||a.href,location.href);
    if(!scope(u)||!main())return false;
    const key=Date.now().toString(36)+Math.random().toString(36).slice(2,8);
    if(!write(PREFIX+key,snapshot(a)))return false;
    // Keep the origin's parent ticket if the learner reads several linked pages.
    u.searchParams.set('cnctx',key);u.searchParams.delete('cnresume');
    location.assign(u.href);return true;
  }
  function returnTicket(id){
    const s=read(PREFIX+id);
    if(!s)return;
    const u=new URL(s.url,location.href);
    if(!scope(u))return;
    u.searchParams.set('cnresume',id);
    location.assign(u.href);
  }
  function strip(){
    if(!context||!scope(new URL(context.url,location.href))||!main())return;
    const bar=document.createElement('div');bar.className='cn-return-strip';bar.setAttribute('role','region');bar.setAttribute('aria-label','学习返回位置');
    const info=document.createElement('span');info.className='cn-origin';info.textContent='正在补充阅读 · 来自 '+context.title;
    const a=document.createElement('a');a.className='cn-return';a.textContent='← 返回 '+context.title;
    const u=new URL(context.url,location.href);u.searchParams.set('cnresume',ticket);a.href=u.href;
    a.addEventListener('click',e=>{if(e.button!==0||e.metaKey||e.ctrlKey)return;e.preventDefault();returnTicket(ticket)});
    bar.append(info,a);
    if(document.querySelector('header #readbar')){document.querySelector('header').append(bar);document.body.classList.add('cn-has-return')}
    else {
      main().prepend(bar);document.body.classList.add('cn-context-page');
      const fragment=location.hash.slice(1);
      const anchor=document.getElementById(fragment)||(fragment.startsWith('sim-')?document.getElementById('scenario'):null);
      if(anchor)requestAnimationFrame(()=>anchor.scrollIntoView({block:'start',behavior:'instant'}));
    }
  }
  function restore(){
    const t=new URL(location.href).searchParams.get('cnresume');
    const s=t&&read(PREFIX+t); if(!s||!main())return;
    // Remove the resume flag from the address as soon as we have the snapshot;
    // an old bookmark remains the same original page and hash.
    history.replaceState(history.state,'',urlWithout('cnresume').href);
    window.CNFlow?.restore?.(s.home);
    const m=main();
    const fields=[...m.querySelectorAll('input:not([type=checkbox],[type=radio],[type=file],[type=password]), select, textarea')];
    for(const item of s.fields||[]){
      const f=item.id?document.getElementById(item.id):fields[item.i];
      if(!f||f.tagName!==item.type||f.value===item.value)continue;
      if(f.tagName==='SELECT'&&![...f.options].some(o=>o.value===item.value))continue;
      f.value=item.value;f.dispatchEvent(new Event('input',{bubbles:true}));f.dispatchEvent(new Event('change',{bubbles:true}));
    }
    const ds=[...m.querySelectorAll('details')];ds.forEach((d,i)=>{d.open=(s.details||[]).includes(i)});
    if(s.stage){let n=Number(s.stage);const counter=document.querySelector('#step-count'),next=document.querySelector('#next-step');
      for(let i=0;i<20&&next&&!next.disabled&&Number(counter?.textContent.match(/^\d+/)?.[0])<n;i++)next.click();}
    requestAnimationFrame(()=>requestAnimationFrame(()=>{window.scrollTo({top:s.y,behavior:'instant'});window.CNFlow?.rememberPosition?.()}));
    try{sessionStorage.removeItem(PREFIX+t)}catch(e){}
  }
  function click(e){
    if(e.defaultPrevented||e.button!==0||e.metaKey||e.ctrlKey||e.shiftKey||e.altKey)return;
    const a=e.target.closest('a[href]');
    if(!a||a.target==='_blank'||a.hasAttribute('download')||a.closest('header, nav, aside, footer,.cn-return-strip,.course-portal,.cn-historic-footer,.cn-standard-footer,.cn-module-index,.flow-controls,.flow-path,.solution-actions,.cn-helper'))return;
    const u=new URL(a.href,location.href);if(!scope(u))return;
    // The homework reader owns its next/previous/hash interactions and in-place helper.
    const curr=location.pathname.split('/').pop();
    if(curr==='homework.html'&&u.pathname===location.pathname)return;
    // Main landing actions and topic selectors are deliberate navigation, not detours.
    const detail=a.closest('.read,.exercise,.practice-item,.auditcard,.block,.note-card,.stage,.source-review,.learning-links,.resource-item,.table-wrap');
    if(!detail)return;
    if(u.pathname===location.pathname&&!u.hash)return;
    if(u.href===location.href)return;
    if(open(a)){e.preventDefault()}
  }
  window.CNContext={open,routeName};
  // At this point the reader and lab scripts have initialized.
  function historic(){
    if(!location.pathname.endsWith('/past-exams.html'))return;
    const cards=[...document.querySelectorAll('[data-exercise]')];
    for(let i=0;i<cards.length;i++){
      const card=cards[i],bar=document.createElement('div');bar.className='cn-historic-footer';
      const prev=document.createElement('a');prev.href=i?'#'+cards[i-1].id:'#historical-questions';prev.textContent=i?'← 上一道':'← 题型目录';
      const next=document.createElement('a');next.href=i+1<cards.length?'#'+cards[i+1].id:'practice.html';next.textContent=i+1<cards.length?'下一道历年变式 →':'全课程综合自测 →';
      next.className='cn-historic-next';bar.append(prev,next);card.append(bar);
      next.addEventListener('click',e=>{
        if(i+1>=cards.length)return;
        e.preventDefault();e.stopPropagation();
        const dest=cards.slice(i+1).find(c=>!c.hidden);
        if(dest){location.hash=dest.id}else{location.hash='historical-questions'}
      });
      prev.addEventListener('click',e=>{e.preventDefault();e.stopPropagation();const dest=cards.slice(0,i).reverse().find(c=>!c.hidden);location.hash=dest?.id||'historical-questions'});
    }
  }
  function standardStudy(){
    const path=location.pathname.split('/').pop(), m=main();if(!m)return;
    const rows=path==='guide.html'?[...m.querySelectorAll('.study-module')]:path==='practice.html'?[...m.querySelectorAll('.study-question')]:[];
    if(!rows.length)return;
    const guide=path==='guide.html';
    const label=i=>guide?'第 '+(i+1)+' 模块':'第 '+(i+1)+' / '+rows.length+' 题';
    function dest(i){return guide?'#'+rows[i].id:'#'+rows[i].querySelector('[data-check]').id}
    for(let i=0;i<rows.length;i++){
      const row=rows[i],bar=document.createElement('div');bar.className='cn-standard-footer';
      const labelEl=document.createElement('span');labelEl.textContent=label(i);
      const prev=document.createElement('a');prev.href=i?dest(i-1):guide?'#framework':'#practice-complete';prev.textContent=i?'← 上一'+(guide?'模块':'题'):'← 返回目录';
      const next=document.createElement('a');next.href=i+1<rows.length?dest(i+1):guide?'practice.html':'past-exams.html#historical-questions';
      next.className='cn-standard-next';next.textContent=i+1<rows.length?'下一'+(guide?'模块':'题')+' →':guide?'进入45题综合自测 →':'进入历年变式 →';
      bar.append(labelEl,prev,next);(guide?row.querySelector('.note-body'):row.querySelector(':scope > div'))?.append(bar);
    }
    if(guide){
      const framework=document.getElementById('framework'),nav=document.createElement('div');nav.className='cn-module-index';nav.setAttribute('aria-label','十模块直接导航');
      for(let i=0;i<rows.length;i++){const a=document.createElement('a');a.href=dest(i);a.textContent=(i+1)+'. '+rows[i].querySelector('h3').textContent;nav.append(a)}
      framework.querySelector('.section-head').after(nav);
    }
  }
  function boot(){strip();historic();standardStudy();restore();document.addEventListener('click',click)}
  if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',boot,{once:true});else boot();
})();
