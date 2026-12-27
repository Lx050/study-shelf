(() => {
 'use strict';
 const slug=document.body.dataset.course;if(!slug)return;
 const root=new URL('./',location.href),key='study-shelf:'+slug+':flow-v1',qsa=(s,n=document)=>Array.from(n.querySelectorAll(s)),qs=(s,n=document)=>n.querySelector(s);
 const scope=u=>u.origin===root.origin&&u.pathname.startsWith(root.pathname)&&/^[a-z0-9_-]+\.html$/.test(u.pathname.slice(root.pathname.length));
 const read=(storage,k,fallback)=>{try{return JSON.parse(storage.getItem(k))??fallback}catch(_){return fallback}};
 const write=(storage,k,v)=>{try{storage.setItem(k,JSON.stringify(v));return true}catch(_){return false}};
 const state=read(localStorage,key,{drafts:{},answers:{},review:{},pos:null});
 for(const k of ['drafts','answers','review'])if(!state[k]||typeof state[k]!=='object')state[k]={};
 const save=()=>write(localStorage,key,state);
 let page=new URL(location.href),activeHelp=null,helpY=0;
 const main=qs('main');if(!main)return;
 const by=id=>document.getElementById(id), questions=qsa('.sf-question'), dialog=by('sf-help'), nav=qs('.sf-nav');
 const currentName=()=>location.pathname.split('/').pop()||'index.html';
 const permitted=u=>scope(u)&&['index.html','guide.html','practice.html','lab.html','logic-lab.html'].includes(u.pathname.split('/').pop());
 const scrollToY=y=>{requestAnimationFrame(()=>requestAnimationFrame(()=>window.scrollTo({top:y,behavior:'instant'})))};
 const pos=(id)=>{if(!id)return;const u=new URL(location.href);u.hash=id;u.searchParams.delete('sfreturn');u.searchParams.delete('sfticket');state.pos={href:u.href,title:id};save()};
 function markActive(){
   if(!nav)return;
   const n=currentName(),h=location.hash;
   for(const a of qsa('.sf-tabs a',nav)){const u=new URL(a.href);let active=false;
      if(n==='guide.html'){if(nav.classList.contains('mc-nav')&&h==='#foundation')active=u.pathname.endsWith('/guide.html')&&u.hash==='#foundation';else active=h==='#rush'?u.hash==='#rush':u.pathname.endsWith('/guide.html')&&u.hash==='#framework';}
      else if(n==='practice.html')active=u.pathname.endsWith('/practice.html');
      else if(n==='index.html')active=h==='#resources'?u.hash==='#resources':u.hash==='#overview';
      a.toggleAttribute('aria-current',active);if(active)a.setAttribute('aria-current','page');
   }
 }
 function clean(href,remove){const u=new URL(href);for(const k of remove)u.searchParams.delete(k);return u}
 const resume=by('sf-resume');
 if(resume&&state.pos){try{const u=new URL(state.pos.href);if(permitted(u)&&!u.pathname.endsWith('/index.html')){resume.href=u.href;resume.hidden=false}}catch(_){}}
 markActive();window.addEventListener('hashchange',()=>{
   markActive();const id=location.hash.slice(1);
   if(by(id)){anchor(id);if(/^(m\d+|example-m\d+)$/.test(id)||by(id)?.classList.contains('sf-question'))pos(id)}
 });
 function anchor(id,mode='instant'){let target=by(id);if(!target)return;for(let p=target.parentElement;p;p=p.parentElement)if(p.tagName==='DETAILS')p.open=true;if(target.tagName==='DETAILS')target.open=true;target.scrollIntoView({block:'start',behavior:mode})}
 function snapshot(title){
   return {url:clean(location.href,['sfreturn']).href,y:scrollY,title,opens:qsa('details',main).map((d,i)=>d.open?i:null).filter(v=>v!==null),
     fields:qsa('textarea,select,input:not([type=checkbox],[type=radio],[type=password],[type=file])',main).map((f,i)=>({i,id:f.id,v:f.value.slice(0,6000),draft:f.classList.contains('sf-draft')})).filter(f=>!f.draft),
     boundary:by('boundary')?.getAttribute('aria-expanded')==='true',
     time:Date.now()};
 }
 const tkey=id=>key+':ticket:'+id;
 function contextLink(href,title) {
   const u=new URL(href,location.href);if(!permitted(u)||u.pathname.endsWith('/index.html')&&u.hash==='#overview')return false;
   const now=Date.now();const id=now.toString(36)+Math.random().toString(36).slice(2,9);
   // Retain bounded session-only detours, including nested returns.
   try {for(let i=sessionStorage.length-1;i>=0;i--){const k=sessionStorage.key(i);if(k?.startsWith(key+':ticket:')){const s=read(sessionStorage,k,null);if(!s||now-s.time>24*3600*1000)sessionStorage.removeItem(k)}}}catch(_){}
   const s=snapshot(title);
   if(!write(sessionStorage,tkey(id),s))return false;
   u.searchParams.set('sfticket',id);u.searchParams.delete('sfreturn');location.assign(u.href);return true;
 }
 function validTicket(id){if(!id||!/^[a-z0-9]{5,30}$/.test(id))return null;const s=read(sessionStorage,tkey(id),null);try{return s&&permitted(new URL(s.url))?s:null}catch(_){return null}}
 const ticket=page.searchParams.get('sfticket'),ctx=validTicket(ticket);
 if(ctx){const strip=document.createElement('div');strip.className='sf-return';strip.setAttribute('role','region');strip.setAttribute('aria-label','学习返回位置');const title=document.createElement('span');title.textContent='补充阅读 · 来自 '+ctx.title;const a=document.createElement('a');a.textContent='← 回到 '+ctx.title;const u=new URL(ctx.url);u.searchParams.set('sfreturn',ticket);a.href=u.href;strip.append(title,a);main.prepend(strip);}
 const remembered=page.searchParams.get('sfreturn'),back=validTicket(remembered);
 if(back){
   page=clean(location.href,['sfreturn']);history.replaceState(history.state,'',page.href);
   const d=qsa('details',main);d.forEach((x,i)=>x.open=back.opens.includes(i));
   const fields=qsa('textarea,select,input:not([type=checkbox],[type=radio],[type=password],[type=file])',main);
   back.fields.forEach(f=>{const item=by(f.id)||fields[f.i];if(item&&item.type!=='password'&&item.type!=='file'){item.value=f.v;if(item.tagName==='SELECT')item.dispatchEvent(new Event('change',{bubbles:true}))}});
   if(back.boundary&&by('boundary')?.getAttribute('aria-expanded')==='false')by('boundary').click();
   scrollToY(back.y);
 }
 let mode=by('sf-mode'),module=by('sf-module'),count=by('sf-filter-count');
 const allowedModes=['all','history','review'];
 if(mode&&module){
   const initMode=page.searchParams.get('mode')||'all',initModule=page.searchParams.get('module')||'';
   mode.value=allowedModes.includes(initMode)&&qsa('option',mode).some(o=>o.value===initMode)?initMode:'all';module.value=qsa('option',module).some(o=>o.value===initModule)?initModule:'';
   const selected=by(location.hash.slice(1))?.closest('.sf-question');
   if(selected&&(!page.searchParams.has('mode')&&!page.searchParams.has('module'))){mode.value='all';module.value=''}
   // Update visible questions and maintain a shareable stable route.
   const visible=()=>questions.filter(q=>!q.hidden);
   function filter(updateUrl=true){let n=0;questions.forEach(q=>{
       const ok=(!module.value||q.dataset.module===module.value)&&(mode.value==='all'||mode.value==='history'&&q.dataset.historical==='true'||mode.value==='review'&&!!state.review[q.id]);q.hidden=!ok;n+=ok?1:0;
     });count.textContent=n+' / '+questions.length+' 题';by('sf-quiz-empty').hidden=!!n;
     if(updateUrl){let u=new URL(location.href);if(mode.value==='all')u.searchParams.delete('mode');else u.searchParams.set('mode',mode.value);if(module.value)u.searchParams.set('module',module.value);else u.searchParams.delete('module');if(!visible().some(q=>'#'+q.id===u.hash))u.hash=visible()[0]?.id||'';history.replaceState(history.state,'',u.href)}
     const list=visible();list.forEach((q,i)=>{qs('[data-sf-prev]',q).disabled=i===0;qs('[data-sf-next]',q).textContent=i===list.length-1?'完成本轮 →':'下一题 →'})
   }
   for(const q of questions){
     const id=q.id,draft=qs('.sf-draft',q),details=qs('.sf-answer',q),btn=qs('[data-sf-answer]',q),review=qs('[data-sf-review]',q);
     draft.value=state.drafts[id]||'';draft.addEventListener('input',()=>{state.drafts[id]=draft.value.slice(0,6000);save();pos(id)});
     details.open=!!state.answers[id];function label(){btn.textContent=details.open?'收起答案与解析':'展开答案与解析';btn.setAttribute('aria-expanded',String(details.open))}
     label();details.addEventListener('toggle',()=>{state.answers[id]=details.open;save();label()});btn.addEventListener('click',()=>{details.open=!details.open;pos(id)});
     function reviewLabel(){const marked=!!state.review[id];q.dataset.reviewed=String(marked);review.textContent=marked?'已标记 · 取消复盘':'标记待复盘';review.setAttribute('aria-pressed',String(marked))}
     reviewLabel();review.addEventListener('click',()=>{state.review[id]=!state.review[id];save();reviewLabel();if(mode.value==='review')filter()});
     qs('input[data-check]',q).addEventListener('change',()=>pos(id));
     qs('[data-sf-prev]',q).addEventListener('click',()=>move(-1,q));qs('[data-sf-next]',q).addEventListener('click',()=>move(1,q));
     q.addEventListener('focusin',()=>pos(id));
   }
   function move(delta,q){const list=visible(),i=list.indexOf(q),next=list[i+delta];if(!next){if(delta>0){const m=module.value;location.href=m?'guide.html#'+m:'index.html#overview'}return}let u=new URL(location.href);u.hash=next.id;history.replaceState(history.state,'',u.href);pos(next.id);anchor(next.id);qs('h3',next).tabIndex=-1;qs('h3',next).focus({preventScroll:true})}
   mode.addEventListener('change',()=>filter());module.addEventListener('change',()=>filter());filter(false);
 }
 if(dialog){
   function openHelper(btn){const id=btn.dataset.sfHelp,tmp=qs('[data-sf-template="'+CSS.escape(id)+'"]');if(!tmp)return;
     activeHelp=btn;helpY=scrollY;qs('.sf-help-body',dialog).replaceChildren(tmp.content.cloneNode(true));qs('.sf-outlink',dialog).href='guide.html#'+id;dialog.showModal();qs('.sf-close',dialog).focus({preventScroll:true});}
   qsa('[data-sf-help]').forEach(btn=>btn.addEventListener('click',()=>openHelper(btn)));
   qs('.sf-close',dialog).addEventListener('click',()=>dialog.close());
   dialog.addEventListener('close',()=>{if(activeHelp){activeHelp.focus({preventScroll:true});scrollToY(helpY)}activeHelp=null});
   qs('.sf-outlink',dialog).addEventListener('click',e=>{if(e.button!==0||e.ctrlKey||e.metaKey)return;const question=activeHelp?.closest('.sf-question');dialog.close();if(contextLink(e.currentTarget.href,question?'第 '+(question.querySelector('.sf-q-kicker')?.textContent.match(/^第 (\d+)/)?.[1]||question.id)+' 题':'当前知识点'))e.preventDefault()});
 }
 document.addEventListener('click',e=>{
   if(e.defaultPrevented||e.button!==0||e.ctrlKey||e.metaKey||e.shiftKey||e.altKey)return;
   const a=e.target.closest('a[href]');if(!a)return;const u=new URL(a.href,location.href);if(!permitted(u))return;
   if(a.closest('.sf-nav,.sf-return,.sf-help,.footer')||a.classList.contains('sf-primary')||a.classList.contains('sf-secondary'))return;
   const from=a.closest('.study-question,.study-module,.plan-block,.source-review,.resource-item,.sf-resource,.note-body,main[data-sf-page]');
   if(a.classList.contains('source-cite')||a.classList.contains('resource-link')||a.closest('.sf-resource')||(from&&u.hash&&u.pathname.endsWith('/guide.html'))||(['lab.html','logic-lab.html'].includes(currentName())&&u.pathname.endsWith('/guide.html')&&u.hash)){
      let title=from?.querySelector('h3,h2')?.textContent?.trim().slice(0,50)||'当前学习位置';
      const question=a.closest('.sf-question');if(question)title='第 '+(question.querySelector('.sf-q-kicker')?.textContent.match(/^第 (\d+)/)?.[1]||question.id)+' 题';
      if(contextLink(u.href,title))e.preventDefault();
   }
 });
 if(location.hash&&!back){const id=location.hash.slice(1);const target=by(id);if(target&&!target.hidden){setTimeout(()=>anchor(id),70);if(/^(m\d+|example-m\d+)$/.test(id)||by(id)?.classList.contains('sf-question'))pos(id)}}
 // The old lab retains its interactive state while a student visits an explanation.
 if(currentName()==='guide.html')for(const el of qsa('.study-module')){
   const add=()=>pos(el.id);
   el.querySelectorAll('summary').forEach(s=>s.addEventListener('click',add));
 }
 const textarea=by('sf-contrib'),feedback=by('sf-contrib-feedback');
 if(textarea&&feedback){
   const defaultText=textarea.value;const emptyPrefix='资料类别：';
   qsa('[data-sf-contribute]').forEach(btn=>btn.addEventListener('click',()=>{
      const cat=btn.closest('.sf-resource').querySelector('h3').textContent;
      textarea.value=defaultText.split('\n').map(line=>line.startsWith(emptyPrefix)?emptyPrefix+cat:line).join('\n');by('contribute').open=true;anchor('contribute');textarea.focus({preventScroll:true});textarea.select();feedback.textContent='已生成该类别模板。请复制或下载；未提交任何资料。';
   }));
   by('sf-correction').addEventListener('click',()=>{textarea.value=defaultText.split('\n').map(line=>line.startsWith(emptyPrefix)?emptyPrefix+'勘误（注明章节/题号）':line).join('\n');feedback.textContent='已准备勘误登记，未提交。'});
   by('sf-copy').addEventListener('click',async()=>{textarea.select();try{await navigator.clipboard.writeText(textarea.value);feedback.textContent='已复制登记模板，未提交。'}catch(_){feedback.textContent='模板已选中，使用浏览器复制，或下载 TXT。'}});
   by('sf-download').addEventListener('click',()=>{const u=URL.createObjectURL(new Blob([textarea.value],{type:'text/plain;charset=utf-8'}));const a=document.createElement('a');a.href=u;a.download=slug+'-资料补充登记.txt';a.click();setTimeout(()=>URL.revokeObjectURL(u),1000);feedback.textContent='已准备下载模板，未提交。'});
 }
})();
