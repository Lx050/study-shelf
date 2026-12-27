/* Book exams keep independent drafts and self-assessments. All text entry stays in this browser. */
(() => {
  'use strict';
  const $=(q,node=document)=>node.querySelector(q);
  const safe=s=>String(s).replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;');
  const letters='ABCDE';
  const button=(label,action,cls='')=>`<button class="act ${cls}" type="button" data-action="${action}">${label}</button>`;
  const goTop=()=>window.scrollTo({top:0,behavior:'instant'});
  for(const root of document.querySelectorAll('.paper')){
    const ver=root.dataset.edition;
    const {questions,figures}=JSON.parse($('script',root).textContent);
    const id='study-shelf:automatic-control:book:1:'+ver;
    const header=$('.paper-state',root),spot=$('.paper-spot',root),index=$('.paper-index',root);
    const total=$(`[data-total="${ver}"]`);
    let local=true,model;
    try {model=JSON.parse(localStorage.getItem(id));}catch{local=false;}
    if(!model?.results)model={current:1,core:false,results:{}};
    const point=n=>model.results[n]?.points;
    const attempted=q=>Number.isInteger(point(q.n));
    const lost=q=>attempted(q)&&point(q.n)<q.points;
    const active=()=>questions.filter(q=>!model.core||q.related);
    const score=items=>items.reduce((sum,q)=>sum+(point(q.n)??0),0);
    const maximum=items=>items.reduce((sum,q)=>sum+q.points,0);
    const status=items=>`已评 ${items.filter(attempted).length}/${items.length} 题　·　${score(items)}/${maximum(items)} 分`;
    function save(){
      try {localStorage.setItem(id,JSON.stringify(model));}catch{local=false;}
      total.textContent=status(questions)+'　·　第 '+model.current+' 题';
    }
    const output=()=>header.innerHTML=`<div class="paper-bar"><b>${status(active())}</b><label><input type="checkbox" data-core ${model.core?'checked':''}>只练课件六章</label></div><progress max="${active().length}" value="${active().filter(attempted).length}"></progress>${local?'':'<small>此浏览器暂时无法保存，关闭页面后记录可能丢失。</small>'}`;
    const markClass=q=>!attempted(q)?'':lost(q)?'bad':'good';
    function board(){
      const set=active();
      const groups=Array.from(new Set(set.map(q=>q.section)));
      index.innerHTML=`<article class="sheet"><h2>答题卡 · ${model.core?'课件六章':'全卷'}</h2>
        <small>✓ 满分　△ 有失分　· 拓展题　空白未评</small>
        ${groups.map(g=>`<h3>${g} <small>${status(set.filter(q=>q.section===g))}</small></h3><div class="palette">${set.filter(q=>q.section===g).map(q=>`<button type="button" data-jump="${q.n}" class="${markClass(q)}" aria-current="${model.current===q.n}">${q.n}${!q.related?'·':''}${attempted(q)?lost(q)?'△':'✓':''}</button>`).join('')}</div>`).join('')}
        <div class="paper-go">${set.some(q=>!attempted(q))?button('继续未评题','pending'):''}${set.some(lost)?button('定位失分题','errors'):''}${button('重新练习','reset')}</div></article>`;
    }
    function display(n){
      const q=questions[n-1];
      if(!q)return;
      model.current=n;
      if(!q.related)model.core=false;
      const entries=active(),i=entries.indexOf(q),entry=model.results[n]??={selection:'',draft:''};
      const saved=attempted(q),revealed=saved||entry.open;
      const choice=q.options.length>0, single=q.section==='单选';
      const right=(letter)=>q.answer.includes(letter);
      const chosen=(letter)=>entry.selection.includes(letter);
      const detail=q.section==='双选'?' · 选两项':q.section==='多选'?' · 选三至五项':'';
      const ask=`<div class="paper-info"><b>${ver.toUpperCase()}${n}　${q.section} · ${q.points} 分${detail}</b><small>书第 ${q.page} 页</small></div>${q.related?'':'<span class="paper-out">拓展 · 非线性或采样</span>'}
          <h2>${safe(q.ask)}</h2>${q.fig?figures[q.fig]:''}`;
      const opts=choice?`<div class="options">${q.options.map((value,j)=>{
        const letter=letters[j],css=saved?right(letter)?'good':chosen(letter)?'bad':'':'';
        return `<button class="${css}" type="button" data-letter="${letter}" aria-pressed="${chosen(letter)}" ${saved?'disabled':''}><b>${letter}</b><span>${safe(value)}</span></button>`;
      }).join('')}</div>`:`<div class="scratch"><textarea rows="${q.section==='计算'?5:2}" aria-label="本题草稿" placeholder="先独立写下答案或列式，草稿自动保存在本机"></textarea></div>`;
      const doIt=revealed?'':button(choice?'核对选择':'展开解析并自评','check','primary');
      let explain='';
      if(revealed){
        const result=choice?(lost(q)?'再算一遍':'答对了'):'参考答案';
        let experiment='';
        if(q.lab){
          const [key,num]=q.lab.split(':');
          experiment=`<details class="book-demo"><summary>改参数验算</summary><div class="work" data-lab="${key}" data-preset="${num}"></div></details>`;
        }
        const grade=choice?'':`<div class="rating"><label>对照步骤给自己打分<select aria-label="本题自评分"><option value="">请选择</option>${Array.from({length:q.points+1},(_,j)=>`<option value="${j}" ${entry.points===j?'selected':''}>${j} / ${q.points} 分</option>`).join('')}</select></label><span data-saved aria-live="polite">${saved?'已记录':''}</span></div>`;
        explain=`<div class="${choice&&lost(q)?'warn':'hint'}" role="status"><b>${result}</b>　${choice?'正确选项 '+q.answer+'，已选 '+entry.selection:safe(q.answer)}</div>
          <ol class="steps">${q.steps.map(x=>'<li>'+safe(x)+'</li>').join('')}</ol>${q.n===questions.length?figures['nl'+ver]:''}${experiment}${grade}
          <div class="paper-go">${button('重做本题','redo')}${q.related?`<a class="act" href="#q${q.related}">回看同类精讲</a>`:''}</div>`;
      }
      const pair=`<div class="pair">${i>0?button('‹ 上一题','prev'):'<a class="act" href="#book">两卷目录</a>'}${button('答题卡','board')}${i+1===entries.length?button('查看得分','finish','primary'):button('下一题 ›','next','primary')}</div>`;
      spot.innerHTML=`<article class="sheet">${ask}${opts}${doIt}<p class="paper-note" role="alert"></p>${explain}</article>${pair}`;
      if(!choice)$('textarea',spot).value=entry.draft;
      save();output();board();
    }
    function move(n){
      display(n);goTop();
    }
    function findNext(test){
      const set=active(),start=set.findIndex(q=>q.n===model.current);
      const q=[...set.slice(start+1),...set.slice(0,start+1)].find(test);
      if(q)move(q.n);
    }
    root.addEventListener('input',ev=>{
      if(ev.target.matches('textarea')){
        model.results[model.current].draft=ev.target.value;
        save();
        if(!local)output();
      }
    });
    root.addEventListener('change',ev=>{
      const el=ev.target;
      if(el.matches('[data-core]')){
        model.core=el.checked;
        const set=active();
        move((set.find(q=>q.n>=model.current)||set[0]).n);
      } else if(el.matches('.rating select')){
        const entry=model.results[model.current];
        if(el.value==='')delete entry.points;else entry.points=Number(el.value);
        $('[data-saved]',root).textContent=el.value===''?'未评分':'已记录';
        save();output();board();
      }
    });
    root.addEventListener('toggle',ev=>{
      if(ev.target.matches('.book-demo[open]')){
        const box=$('.work',ev.target);
        if(!box.hasChildNodes())window.examLab(box);
      }
    },true);
    root.addEventListener('click',ev=>{
      const b=ev.target.closest('button');
      if(!b||b.disabled)return;
      if(b.dataset.jump){move(+b.dataset.jump);return;}
      const n=model.current,entry=model.results[n],q=questions[n-1];
      const c=b.dataset.letter;
      if(c){
        entry.selection=q.section==='单选'?c:entry.selection.includes(c)?entry.selection.replace(c,''):[...entry.selection,c].sort().join('');
        for(const option of spot.querySelectorAll('[data-letter]'))option.setAttribute('aria-pressed',entry.selection.includes(option.dataset.letter));
        $('.paper-note',spot).textContent='';save();return;
      }
      const set=active(),i=set.indexOf(q);
      switch(b.dataset.action){
        case 'check':
          if(q.options.length){
            const minimum={单选:1,双选:2,多选:3}[q.section];
            if(entry.selection.length<minimum||(minimum===2&&entry.selection.length!==2)){
              $('.paper-note',spot).textContent=minimum===3?'请选三至五项。':minimum===2?'请选两项。':'请先选择答案。';return;
            }
            entry.points=q.answer===entry.selection?q.points:0;
          }
          entry.open=true;display(n);break;
        case 'redo':delete entry.points;entry.open=false;entry.selection='';move(n);break;
        case 'next':move(set[i+1]?.n);break;
        case 'prev':move(set[i-1]?.n);break;
        case 'errors':findNext(lost);break;
        case 'pending':findNext(q=>!attempted(q));break;
        case 'finish':
        case 'board': index.scrollIntoView({block:'start'});break;
        case 'reset':
          if(confirm('重新练习当前范围的题目？将清除所选范围内的得分和选项，保留文字草稿。')){
            for(const q of set)if(model.results[q.n]){
              const item=model.results[q.n];delete item.points;item.selection='';item.open=false;
            }
            move(set[0].n);
          }
          break;
      }
    });
    for(const a of document.querySelectorAll(`a[data-pick][href="#sample-${ver}"]`)){
      a.addEventListener('click',()=>display(+a.dataset.pick));
    }
    display(model.current);
  }
})();
