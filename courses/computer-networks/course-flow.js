/* Course-only study flow. Original chapter/quiz data and interactive labs
 * remain the source of truth. No network requests or personal data upload. */
(() => {
 'use strict';
 const storage='cn.flow.v1', resumes='cn.resume.v1';
 const get=id=>document.getElementById(id), all=(q,p=document)=>[...p.querySelectorAll(q)];
 const learn=['start','units','core','a11','a20','a10','pipes','apps','b11','b12','b16','http','b10','b11p','c1','c3','rdt','tcp','c37','cong','c46','d3','d21','dijkstra','ip','d16','d19','config','parity','crc','aloha','arp','wifi'];
 const tasks=['a11','a20','a10','b11','b12','b16','b10','b11p','c1','c3','c37','c46','d3','d21','d16','d19'];
 const labs=['a10','b10','b11p','c3','c37','c46','dijkstra','d16','d19','parity','crc','aloha'];
 const rush=['rush','rush2','rush3'];
 const prereq={a11:['core'],a20:['core'],a10:['units','core'],b11:['apps'],b12:['apps'],b16:['apps'],b10:['http'],b11p:['http','b10'],c1:['start','apps'],c3:['units'],c37:['rdt','tcp'],c46:['cong','tcp'],d3:['start'],d21:['d3','dijkstra'],d16:['ip'],d19:['ip','d16']};
 const sequences={learn,tasks,labs,rush};
 const names={learn:'系统学习',tasks:'本期作业',labs:'动手演算',rush:'30 分钟急救',quiz:'本期自测'};
 const headings={learn:'系统学习顺序',tasks:'按16道作业练习',labs:'按12组演算练习',rush:'三阶段急救'};
 const state = (()=>{try{return JSON.parse(sessionStorage.getItem(storage)||'{}')}catch(e){return {}}})();
 let routeKey='', activeId='', mode='learn', scrollTimer=0, restoring=false, helperOrigin=null, helperStack=[];
 const persist=()=>{try{sessionStorage.setItem(storage,JSON.stringify(state))}catch(e){}};
 const title=id=>meta[id]?.title||get(id)?.querySelector('h1')?.textContent.trim()||'课程学习';
 const label=id=>meta[id]?.tag.match(/[RP]\d+/)?.[0]||null;
 function modeFor(id,tail){
   if(rush.includes(id))return 'rush';
   if(['tasks','labs','quiz'].includes(id))return id;
   if(sequences[tail]?.includes(id))return tail;
   if(tail==='live')return 'labs';
   if(tasks.includes(id))return 'tasks';
   return 'learn';
 }
 function hashFor(id,m){return '#'+id+(id==='quiz'||id==='tasks'||id==='labs'||rush.includes(id)?'':m==='labs'?'/live':m==='learn'||m==='tasks'?'/'+m:'')}
 function learnOrder(){return sequences[mode]||learn}
 function record(el){
   if(!el||!routeKey||restoring)return;
   const r=state[routeKey]||{};r.y=scrollY;
   const q=el.querySelector('.solution');if(q)r.folded=q.hidden;
   r.details=all('details',el).map((d,i)=>d.open?i:null).filter(i=>i!==null);
   const fields=all('input:not([type=checkbox],[type=radio],[type=file]),textarea,select',el);
   r.inputs=fields.map(f=>f.value);
   const counter=el.querySelector('.lab .counter');r.labStep=counter?.textContent.match(/^\d+/)?.[0]||null;
   const bits=all('.lab [data-pos]',el);r.flips=bits.filter(x=>x.classList.contains('flip')).map(x=>x.dataset.pos);
   if(activeId==='quiz'){r.qa=structuredClone(qa);r.at=data.at;r.filter=data.filter}
   state[routeKey]=r;persist();
 }
 function rememberPosition(){record(get(activeId))}
 function restoreView(s,v){
   if(!s||!v)return;
   if(typeof s.folded==='boolean')setFold(v,s.folded);
   if(Array.isArray(s.details))all('details',v).forEach((d,i)=>d.open=s.details.includes(i));
   if(v.id==='quiz'&&s.qa&&s.at===data.at){qa=structuredClone(s.qa);quizDraw()}
   const fs=all('input:not([type=checkbox],[type=radio],[type=file]),textarea,select',v);
   if(Array.isArray(s.inputs))fs.forEach((f,i)=>{if(s.inputs[i]!==undefined&&f.value!==s.inputs[i]){f.value=s.inputs[i];f.dispatchEvent(new Event('input',{bubbles:true}));f.dispatchEvent(new Event('change',{bubbles:true}))}});
   if(s.labStep!==null&&s.labStep!==undefined){
     const lab=v.querySelector('.lab'),counter=lab?.querySelector('.counter');
     for(let i=0;i<100&&counter;i++){
       const cur=Number(counter.textContent.match(/^\d+/)?.[0]),desired=Number(s.labStep);
       if(!Number.isFinite(cur)||cur===desired)break;
       const dir=cur<desired?'1':'-1';const btn=lab.querySelector('[data-st="'+dir+'"],[data-move="'+dir+'"]');
       if(!btn||btn.disabled)break;btn.click();
     }
   }
   if(Array.isArray(s.flips)){
     for(const old of all('.lab [data-pos]',v)){const pos=old.dataset.pos,cur=v.querySelector('.lab [data-pos="'+pos+'"]');
       if(cur?.classList.contains('flip')!==s.flips.includes(pos))cur?.click();
     }
   }
 }
 function markResume(){
   if(!sequences[mode]?.includes(activeId)&&activeId!=='quiz')return;
   if(new URL(location.href).searchParams.has('cnctx'))return;
   try{localStorage.setItem(resumes,JSON.stringify({href:'homework.html?v=network-flow-3'+hashFor(activeId,mode),id:activeId,title:activeId==='quiz'?'第 '+(data.at+1)+' / 50 题':title(activeId),mode,names:names[mode],time:Date.now()}))}catch(e){}
 }
 function beforeRoute(){clearTimeout(scrollTimer);if(!restoring&&activeId)record(get(activeId))}
 function afterRoute(id,tail){
   activeId=id;mode=modeFor(id,tail);routeKey=location.hash||'#home';
   const v=get(id);if(!v)return;
   restoring=true;
   all('.flow-tabs a').forEach(a=>{if(a.dataset.flowMode===mode)a.setAttribute('aria-current','true');else a.removeAttribute('aria-current')});
   drawPath(v);drawFooter(v);
   all('#nav a').forEach(a=>{const target=a.dataset.flowLesson;if(target)a.href=hashFor(target,sequences[mode]?.includes(target)?mode:learn.includes(target)?'learn':mode)});
   const s=state[routeKey];
   if(tasks.includes(id)&&!s){setFold(v,true)}
   if(tail==='live'||mode==='labs')setFold(v,false);
   if(s)restoreView(s,v);
   if(tail==='live')setFold(v,false);
   all('#nav a').forEach(a=>a.classList.toggle('active',a.hash.slice(1).split('/')[0]===(id.startsWith('rush')?'rush':id)));
   positionNav();markResume();
   requestAnimationFrame(()=>requestAnimationFrame(()=>{
      const saved=state[routeKey];
      if(saved&&Number.isFinite(saved.y))window.scrollTo({top:saved.y,behavior:'instant'});
      else if(tail==='live')v.querySelector('.lab')?.scrollIntoView({block:'start'});
      else window.scrollTo({top:0,behavior:'instant'});
      restoring=false;reading();
   }));
 }
 function drawPath(v){
   let path=v.querySelector(':scope > .flow-path');
   if(!path){path=document.createElement('div');path.className='flow-path';v.prepend(path)}
   path.replaceChildren();
   const a=document.createElement('a');a.href=mode==='tasks'?'#tasks':mode==='labs'?'#labs':'#home';
   a.textContent=mode==='tasks'?'‹ 作业目录':mode==='labs'?'‹ 演算目录':'‹ 本期学习目录';
   if(v.id==='tasks'||v.id==='labs'||v.id==='home'){a.href='index.html#overview';a.textContent='‹ 课程总目录'}
   const t=document.createElement('span');const seq=sequences[mode],i=seq?.indexOf(v.id)??-1;
   t.textContent=(names[mode]||'本期学习')+(i>=0?'  ·  '+(i+1)+' / '+seq.length:'');
   path.append(a,t);
 }
 function drawFooter(v){
   const old=v.querySelector(':scope > footer.stepfoot');
   if(!old||!sequences[mode]?.includes(v.id))return;
   const seq=learnOrder(),i=seq.indexOf(v.id),prev=seq[i-1],next=seq[i+1]||'quiz';
   let panel=v.querySelector(':scope > .flow-controls');
   if(!panel){panel=document.createElement('footer');panel.className='flow-controls';old.after(panel)}
   old.hidden=true;panel.replaceChildren();
   const nextA=document.createElement('a');nextA.className='flow-next';nextA.href=hashFor(next,mode);
   const titleText=next==='quiz'?'进入本期闭卷自测':title(next);
   let cap=document.createElement('span');let k=document.createElement('small');k.className='nav-kicker';k.textContent=next==='quiz'?'下一步 · 检查掌握程度':mode==='rush'?'下一阶段':mode==='tasks'?'下一道作业 '+(label(next)||''):mode==='labs'?'下一组演算':'下一讲';
   let caption=document.createElement('strong');caption.className='nav-caption';caption.textContent=titleText;
   cap.append(k,caption);nextA.append(cap,document.createTextNode('→'));
   const prevA=document.createElement('a');prevA.className='flow-prev';prevA.href=prev?hashFor(prev,mode):mode==='tasks'?'#tasks':mode==='labs'?'#labs':'#home';
   prevA.textContent=prev?'← '+(mode==='tasks'?'上一题':mode==='rush'?'上一阶段':mode==='labs'?'上一组':'上一讲'):'← 返回目录';
   const done=old.querySelector('[data-done]');panel.append(nextA,prevA);
   if(done)panel.append(done.cloneNode(true));
   else{const a=document.createElement('a');a.className='flow-index';a.href='index.html#overview';a.textContent='课程总目录';panel.append(a)}
   updateProgress();
 }
 function setFold(v,folded){
   const s=v?.querySelector('.solution'),b=v?.querySelector('[data-fold]');
   if(!s||!b)return;
   s.hidden=folded;
   b.textContent=folded?'查看逐步解析 ↓':'收起解析 · 再做一遍';
   b.setAttribute('aria-expanded',String(!folded));
   const lab=v.querySelector('.tolab');if(lab)lab.hidden=folded;
 }
 function enhanceQuestions(){
   for(const id of tasks){
     const v=get(id),button=v.querySelector('[data-fold]'),controls=button.parentElement;
     controls.classList.add('solution-actions');controls.prepend(button);button.setAttribute('aria-expanded','true');
     button.textContent='收起解析 · 再做一遍';
     const p=document.createElement('p');p.className='question-prereq';p.append(document.createTextNode('不会做？先补相关知识：'));
     for(const k of prereq[id]||[]){const a=document.createElement('a');a.href='#'+k;a.className='helper-inline';a.textContent=(title(k));p.append(a,document.createTextNode('　'))}
     controls.before(p);
     const d=document.createElement('details');d.className='question-draft';
     let sum=document.createElement('summary');sum.textContent='我的草稿（可选）';
     const input=document.createElement('textarea');input.setAttribute('aria-label','本题草稿');input.placeholder='先写条件、公式和自己的答案…';input.rows=3;
     const status=document.createElement('small');status.className='draft-status';status.textContent='仅保存在当前浏览器，不上传。';
     data.drafts=data.drafts||{};input.value=data.drafts[id]||'';
     input.addEventListener('input',()=>{data.drafts[id]=input.value;save();status.textContent='已保存在本机';rememberPosition()});
     d.append(sum,input,status);controls.before(d);
     const note=document.createElement('p');note.className='flow-reading-note';note.textContent='先写自己的思路，再打开逐步解析；想验证数值时使用题内演算。';controls.before(note);
   }
   for(const b of all('[data-fold]')){b.setAttribute('aria-expanded','true');b.textContent='收起解析 · 再做一遍';b.parentElement.classList.add('solution-actions')}
   for(const a of all('#tasks a.entry'))a.href=hashFor(a.hash.slice(1),'tasks');
   for(const a of all('#home .chapterlink,#home .chev,#home .glass')){if(learn.includes(a.hash.slice(1)))a.href=hashFor(a.hash.slice(1),'learn')}
   for(const a of all('#home .chapterqs a'))if(tasks.includes(a.hash.slice(1)))a.href=hashFor(a.hash.slice(1),'tasks');
   const intro=document.createElement('div');intro.className='flow-home-intro';intro.innerHTML='<strong>从头学：按章节依次学。</strong> 先理解概念，把作业当作当堂练习；一个阶段完成后按绿色下一步。只想做题，可直接选择“本期作业”。';get('home').querySelector('.hero').after(intro);
   const tasksView=get('tasks');tasksView.querySelector('p.sub').textContent='按 16 道作业练习。每题先自行思考，按需补知识，打开解析，再进入下一题；不会跳进其他学习序列。';
   const start=document.createElement('a');start.href=hashFor(tasks[0],'tasks');start.className='flow-start-button';start.textContent='开始本期作业 · 第 1 / 16 题 →';tasksView.querySelector('p.sub').after(start);
   for(const id of ['rush','rush2','rush3']){let v=get(id);const note=document.createElement('p');note.className='flow-reading-note';note.textContent='点题号可原位补看解法，关闭后回到当前急救阶段，不中断复习顺序。';v.querySelector('h1').after(note)}
 }
 function helperShow(id,trigger){
   const v=get(id);if(!v||(!meta[id]&&!v.classList.contains('lesson')))return false;
   const modal=get('cn-helper'),content=get('cn-helper-content');
   if(!modal.open){helperOrigin={id:activeId,y:scrollY,focus:trigger,route:routeKey};helperStack=[];record(get(activeId));modal.showModal();}
   else{if(helperStack.at(-1)!==id)helperStack.push(id)}
   if(!helperStack.length)helperStack=[id];
   const active=helperStack.at(-1);drawHelper(active);return true;
 }
 function drawHelper(id){
   const content=get('cn-helper-content'),v=get(id);
   const titleEl=document.createElement('h2');titleEl.textContent=title(id);
   const read=v.querySelector(':scope > .read');content.replaceChildren(titleEl);
   const marker=document.createElement('p');marker.className='flow-reading-note';marker.textContent='补充知识 · 此处只阅读原有解法，不改变你的学习顺序。';content.append(marker);
   const clone=read?.cloneNode(true);if(clone){
      all('[id]',clone).forEach(e=>e.removeAttribute('id'));
      all('button,input,textarea,select,.question-draft,.solution-actions,.question-prereq,.flow-reading-note,.lab,.refs',clone).forEach(e=>e.remove());
      all('[hidden]',clone).forEach(e=>e.removeAttribute('hidden'));
      all('figure',clone).forEach(e=>{e.removeAttribute('tabindex');e.removeAttribute('role')});
      content.append(clone);
   }
   const backLabel=helperOrigin?.id==='quiz'?'自测第 '+(data.at+1)+' 题':rush.includes(helperOrigin?.id)?'急救 '+(rush.indexOf(helperOrigin.id)+1)+' / 3 阶段':label(helperOrigin?.id)?'原题 '+label(helperOrigin.id):'原学习位置';
   get('cn-helper-return').textContent='← 返回'+backLabel;
   get('cn-helper-origin').textContent='你仍在：'+title(helperOrigin.id);
   get('cn-helper-back').hidden=helperStack.length<2;
   get('cn-helper-full').href=hashFor(id,'learn');
   get('cn-helper').scrollTop=0;get('cn-helper-return').focus({preventScroll:true});
 }
 function closeHelper(){
   const d=get('cn-helper');if(d.open)d.close();
 }
 function install(){
   const d=document.createElement('dialog');d.id='cn-helper';d.className='cn-helper';d.setAttribute('aria-label','原位补充知识');
   d.innerHTML='<div class="cn-helper-head"><button type="button" id="cn-helper-return" class="cn-helper-return"></button><small id="cn-helper-origin"></small><button type="button" id="cn-helper-back" class="cn-helper-back" hidden>‹ 上一个补充知识</button></div><div id="cn-helper-content" class="cn-helper-content"></div><div class="cn-helper-bottom"><a id="cn-helper-full" href="#start">进入本讲完整交互 ↗</a><button type="button" id="cn-helper-close">返回原学习位置</button></div>';
   document.body.append(d);
   d.addEventListener('close',()=>{const origin=helperOrigin;if(origin){requestAnimationFrame(()=>{window.scrollTo({top:origin.y,behavior:'instant'});origin.focus?.focus({preventScroll:true});rememberPosition()})}helperOrigin=null;helperStack=[]});
   get('cn-helper-return').onclick=closeHelper;get('cn-helper-close').onclick=closeHelper;
   get('cn-helper-back').onclick=()=>{if(helperStack.length>1){helperStack.pop();drawHelper(helperStack.at(-1))}};
   get('cn-helper-full').onclick=e=>{e.preventDefault();const a=e.currentTarget,href=a.href;rememberPosition();if(!window.CNContext?.open(a,href)){closeHelper();msg('无法保存当前返回位置，请在此阅读或关闭后继续。')}};
   enhanceQuestions();
   all('#nav a').forEach(a=>{const target=a.hash.slice(1);if(meta[target]&&learn.includes(target))a.dataset.flowLesson=target;});
   // Capture before the original global click handler. Keep the hash and every
   // old direct bookmark valid; only reference clicks use the reading layer.
   document.addEventListener('click',e=>{
      if(e.button!==0||e.ctrlKey||e.metaKey||e.shiftKey||e.altKey)return;
      const a=e.target.closest('a[href]');if(!a)return;
      if(a.closest('.cn-helper-bottom,.cn-helper-head'))return;
      const url=new URL(a.href,location.href);if(url.pathname!==location.pathname||url.origin!==location.origin||!url.hash)return;
      const id=url.hash.slice(1).split('/')[0];
      if(meta[id]&&a.closest('.read,.question-prereq,.cn-quiz-review,.cn-helper-content')&&!a.closest('.flow-controls,.stepfoot,.flow-path')){
        if(helperShow(id,a)){e.preventDefault();e.stopImmediatePropagation();}
      }else if(!a.closest('.cn-helper'))rememberPosition();
   },true);
   window.addEventListener('scroll',()=>{if(restoring)return;clearTimeout(scrollTimer);scrollTimer=setTimeout(rememberPosition,120)},{passive:true});
   window.addEventListener('pagehide',()=>{rememberPosition()});
   document.addEventListener('toggle',e=>{if(e.target.closest?.('.view.visible')){clearTimeout(scrollTimer);scrollTimer=setTimeout(rememberPosition,80)}},true);
 }
 function snapshot(){rememberPosition();return {id:activeId,route:routeKey,view:state[routeKey],mode,at:data.at,filter:data.filter}}
 function restore(s){if(!s||s.id!==activeId)return;restoring=true;if(s.id==='quiz'){data.at=s.at;data.filter=s.filter;save();quizDraw()}restoreView(s.view,get(activeId));restoring=false}
 function changeQuestion(){clearTimeout(scrollTimer);delete state[routeKey];persist();requestAnimationFrame(markResume)}
 window.CNFlow={install,beforeRoute,afterRoute,setFold,rememberPosition,snapshot,restore,changeQuestion,markResume};
})();
