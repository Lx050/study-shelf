(() => {
  'use strict';
  const $ = (q,r=document)=>r.querySelector(q);
  const all = (q,r=document)=>Array.from(r.querySelectorAll(q));
  const norm = s=>s.normalize('NFKC').replace(/[–—－]/g,'-').replace(/\s+/g,'').toLowerCase();
  const escape = s=>String(s).replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;');
  const filter=$('#hwfind');
  function findRows(){
    const word=norm(filter.value);
    let count=0;
    for(const group of all('.hw-group')){
      let shown=0;
      for(const row of all('[data-row]',group)){
        const key=norm($('span',row).textContent);
        row.hidden=!(key===word || (!/^\d+-\d+$/.test(word) && norm(row.textContent).includes(word)));
        if(!row.hidden)shown++;
      }
      group.hidden=!shown;
      count+=shown;
    }
    $('#hwcount').textContent=word?(count?'找到 '+count+' 组':'没找到匹配项，试试 7-10 或清空搜索框。'):'';
  }
  filter.addEventListener('input',findRows);
  addEventListener('pageshow',findRows);
  function learningPath(){
    const steps=all('#ss-learning-path .ss-steps a');
    [['class','看串讲'],['homework','练作业'],['mock','做模考']].forEach(([dest,name],i)=>{
      if(steps[i]){
        steps[i].setAttribute('href','#'+dest);
        $('span',steps[i]).textContent=name;
      }
    });
  }
  addEventListener('DOMContentLoaded',learningPath);
  addEventListener('hashchange',()=>requestAnimationFrame(learningPath));
  function deck(box){
    const name=box.dataset.setname, oral=name==='oral';
    const app=$('.deck-app',box), data=JSON.parse($('script',box).textContent);
    const key='study-shelf:communication:v2:'+name;
    let saved=true,state={index:0,answers:{}};
    try{
      const stored=JSON.parse(localStorage.getItem(key));
      if(stored?.answers && data[stored.index])state=stored;
    }catch{saved=false;}
    function save(){
      try{localStorage.setItem(key,JSON.stringify(state));}catch{saved=false;}
      const n=$('.storage-note',app);
      if(n)n.textContent=saved?'进度和草稿只保存在此浏览器。':'浏览器无法保存，刷新前请自行保留草稿。';
    }
    const weights=q=>oral?[1,1,1]:q.section==='计算'?[5,5,5]:[3,3,4];
    const maxScore=q=>oral?3:q.answer?2:q.section==='简答'?10:15;
    function correct(q,text){
      const s=norm(text);
      if(q.options||q.answer==='11011')return s===norm(q.answer);
      return /^\d+(\.\d+)?$/.test(s) && Number(s)===Number(q.answer);
    }
    function grade(i){
      const q=data[i],a=state.answers[i];
      if(!a?.open)return null;
      if(q.answer)return correct(q,a.text)?2:0;
      return weights(q).reduce((v,w,k)=>v+(a.mark[k]?w:0),0);
    }
    const blank=()=>({text:'',open:false,mark:[false,false,false]});
    function stats(){
      const values=data.map((q,i)=>grade(i));
      const regarded=values.filter(x=>x!=null).length;
      const good=values.filter((x,i)=>x===maxScore(data[i])).length;
      const score=values.reduce((s,x)=>s+(x||0),0);
      $('.deck-summary',app).textContent=oral?`掌握 ${good} / ${data.length}　已核对 ${regarded} 题`:
        `已得 ${score} / 100 分　已核分 ${regarded} / ${data.length} 题`;
      $('progress',app).value=oral?good:score;
      all('[data-jump-to]',app).forEach((btn,i)=>{
        const status=values[i]===null?(state.answers[i]?.text?'已作答':'未作答'):values[i]===maxScore(data[i])?'已掌握':'待巩固';
        btn.dataset.status=status;
        btn.setAttribute('aria-label',`第 ${i+1} 题，${data[i].section}，${status}`);
        $('.deck-sign',btn).textContent=({'未作答':'','已掌握':'✓','待巩固':'△','已作答':'•'})[status];
      });
      $('[data-do="miss"]',app).disabled=good===regarded;
      $('[data-do="pending"]',app).disabled=regarded===data.length;
      const single=$('.deck-point',app);
      if(single)single.textContent=(oral?'已答到 ':'本题 ')+grade(state.index)+' / '+maxScore(data[state.index])+(oral?' 点':' 分');
      save();
    }
    function render(jump=false){
      const i=state.index,q=data[i],a=state.answers[i]??=blank();
      const actions=(op,label,cls='',off=false)=>`<button class="act ${cls}" type="button" data-do="${op}" ${off?'disabled':''}>${label}</button>`;
      let nav='',last='';
      data.forEach((item,j)=>{
        if(last!==item.section){
          nav+=(last?'</div>':'')+`<p>${escape(item.section)}</p><div class="deck-grid">`;
          last=item.section;
        }
        nav+=`<button type="button" data-jump-to="${j}" ${i===j?'aria-current="step"':''}>${j+1}<span class="deck-sign"></span></button>`;
      });
      let field=q.options?'<div class="comm-options">'+q.options.map((o,k)=>{
        const letter='ABCD'[k];
        return `<button type="button" data-pick="${letter}" aria-pressed="${a.text===letter}" ${a.open?'disabled':''}><b>${letter}</b> ${escape(o)}</button>`;
      }).join('')+'</div>':q.answer?'<input class="deck-draft" type="text" inputmode="decimal" maxlength="48" aria-label="填空答案" placeholder="只填数值，不写单位">':
        '<textarea class="deck-draft" maxlength="6000" rows="4" aria-label="本题草稿" placeholder="在这里写，或先在纸上作答"></textarea>';
      let result='';
      if(a.open){
        if(q.answer){
          const ok=correct(q,a.text);
          result=`<p class="${ok?'hint':'warn'}">${ok?'答对了':'再核对一下'}　正确答案为 <b>${escape(q.answer)}</b></p><p>${escape(q.steps[0])}</p>`;
        }else{
          result='<h3>勾选自己答到的要点</h3>'+q.steps.map((line,k)=>`<label class="comm-check"><input type="checkbox" data-tick="${k}" ${a.mark[k]?'checked':''}><span><b>${oral?'要点 '+(k+1):weights(q)[k]+' 分'}</b>　${escape(line)}</span></label>`).join('');
        }
        result+=`<div class="deck-tools"><strong class="deck-point" aria-live="polite"></strong><a class="act" href="#q${q.ref}">看相关精讲</a>${actions('retry','重答本题')}</div>`;
      }
      const label=oral?'对照三个要点':q.answer?'核对答案':'查看评分步骤';
      app.innerHTML=`<div class="deck-progress"><strong class="deck-summary" aria-live="polite"></strong><progress max="${oral?data.length:100}"></progress></div>
        <details class="sheet deck-nav"><summary>答题卡 · 第 ${i+1} / ${data.length} 题</summary>
        <small>• 已作答　✓ 已掌握　△ 待巩固</small>${nav}</div></details>
        <article class="sheet deck-task"><small>${escape(q.section)}　${i+1} / ${data.length} ${oral?'':' · '+maxScore(q)+' 分'}</small>
        <h2 tabindex="-1">${escape(q.ask)}</h2>${field}
        <div class="deck-answer">${a.open?result:actions('show',label,'primary')}</div><div class="deck-alert" role="status"></div>
        <div class="pair">${actions('prev','‹ 上一题','',i===0)}${actions(i===data.length-1?'first':'next',i===data.length-1?'回第一题':'下一题 ›',a.open?'primary':'')}</div></article>
        <div class="deck-tools">${actions('pending','下个未核对')+actions('miss','下个待巩固')+actions('clear','重新开始')}</div><small class="storage-note"></small>`;
      const draft=$('.deck-draft',app);
      if(draft){
        draft.value=a.text;
        draft.readOnly=a.open&&!!q.answer;
        draft.addEventListener('input',()=>{a.text=draft.value;stats();});
        if(q.answer)draft.addEventListener('keydown',ev=>{if(ev.key==='Enter'&&!ev.isComposing)$('[data-do="show"]',app)?.click();});
      }
      stats();
      if(jump&&location.hash==='#'+name){
        $('.deck-task h2',app).focus({preventScroll:true});
        app.scrollIntoView({block:'start',behavior:'instant'});
      }
    }
    function goto(index){
      state.index=index;render(true);
    }
    app.addEventListener('change',ev=>{
      const k=ev.target.dataset.tick;
      if(k!==undefined){
        state.answers[state.index].mark[+k]=ev.target.checked;
        stats();
      }
    });
    app.addEventListener('click',ev=>{
      const b=ev.target.closest('button');
      if(!b||b.disabled)return;
      const i=state.index,a=state.answers[i],q=data[i],op=b.dataset.do;
      if(b.dataset.jumpTo!=null)return goto(+b.dataset.jumpTo);
      if(b.dataset.pick){
        a.text=b.dataset.pick;
        for(const x of all('[data-pick]',app))x.setAttribute('aria-pressed',x===b);
        $('.deck-alert',app).textContent='';
        return stats();
      }
      if(op==='next')return goto(i+1);
      if(op==='prev')return goto(i-1);
      if(op==='first')return goto(0);
      if(op==='clear'){
        if(confirm('清除这套'+(oral?'简答练习':'模拟卷')+'的草稿和分数，重新开始？')){
          state.answers={};goto(0);
        }
        return;
      }
      if(op==='miss'||op==='pending'){
        for(let offset=1;offset<=data.length;offset++){
          const j=(i+offset)%data.length,s=grade(j);
          if(op==='miss'?s!==null&&s<maxScore(data[j]):s===null)return goto(j);
        }
      }
      if(op==='show'){
        if(q.answer&&!a.text.trim()){
          $('.deck-alert',app).textContent=q.options?'请先选一个答案。':'请先填入答案。';return;
        }
        a.open=true;
        render();
        $('.deck-answer',app).scrollIntoView({block:'nearest'});
      }
      if(op==='retry'){
        state.answers[i]=blank();render(true);
      }
    });
    if(oral)for(const link of all('[data-card]'))link.addEventListener('click',()=>goto(Number(link.dataset.card)-1));
    render();
  }
  all('.review-deck').forEach(deck);
})();
