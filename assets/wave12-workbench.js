/* Original, site-contained teaching models. No experimental measurements or student records. */
(()=>{
'use strict';
const name=document.body.dataset.course, q=s=>document.querySelector(s),ns='http://www.w3.org/2000/svg';
const models={
 'physics-experiment':{
  presets:['一周期 · 偏长','十周期 · 偏长','二十周期 · 偏短'],axes:['周期数 N','总启停偏差 δ（s）'],options:[[1,5,10,20],[-.20,0,.20]],start:[[0,2],[2,2],[3,0]],choices:['偏长 0.20 s','偏长 0.02 s','偏短 0.01 s'],ask:'用预设条件比较，估计周期与真值之差是哪一个？',
  calc(n,d){let raw=n+d;return [n+' × 1.000 s + ('+d.toFixed(2)+' s) = '+raw.toFixed(2)+' s','估计周期 '+(raw/n).toFixed(3)+' s','偏差 '+(d/n).toFixed(3)+' s','真周期设为 1.000 s；固定启停偏差除以 N。时钟比例误差不能靠多计几个周期消除。']},
  paint(a,n,d){a.line(34,103,316,103);for(let i=0;i<=n;i++)a.line(40+270*i/n,94,40+270*i/n,112);a.t(175,61,n+' 个周期 · 同相位开始与结束');a.t(175,157,'读数合计 '+(n+d).toFixed(2)+' s')}
 },
 'paleontology':{
  presets:['外壁压印','内腔充填','行走痕迹'],choices:['外模','内核','遗迹化石'],ask:'现有证据最能支持哪一类？',
  calc(i){return [
   ['岩石表面印有原壳外壁的凹形纹饰','原壳已经消失','保留外表负形','外模记录外壁的负形；仅见壳形轮廓不能据此确定物种。'],
   ['沉积物原先填满原壳的内部','壳体溶失，充填物留下','保留内腔正形','内核取形于壳内空间，外壳表面细节未必能留下。'],
   ['一列左右交替的凹痕','没有找到造迹者身体','记录活动方式','遗迹保存的是活动证据。可讨论步态，但并不只凭此图确定造迹物种。']][i]},
  paint(a,i){if(i===2){for(let j=0;j<7;j++){let x=52+j*39,y=j%2?112:77;a.ellipse(x,y,12,6,-24);a.ellipse(x+8,y-7,4,3,-22)}}else if(i===0){for(let j=0;j<5;j++)a.curve('M'+(65+15*j)+' 63 Q175 '+(213-15*j)+' '+(285-15*j)+' 63','none');a.line(60,61,291,61)}else{a.curve('M70 136Q162 4 280 135Q181 160 70 136Z','#d5b58b');for(let j=0;j<5;j++)a.ellipse(140+j*15,105+(j%2)*13,2,2,0)}a.t(175,174,['压印外壁 · 剖面示意','壳内充填 · 剖面示意','古生物活动 · 俯视示意'][i])}
 },
 'software-engineering':{
  presets:['新建工单','已接单','已关闭'],choices:['接单','完成','重新打开'],ask:'从当前状态出发，尝试任一操作。合法操作才会改变工单。',
  calc(i){return ['当前状态：'+['新建','处理中','已关闭'][i],'许可事件：'+['接单','完成','重新打开'][i],'成功终态：'+['处理中','已关闭','新建'][i],'教学规则，可重新打开已关闭工单。现实系统应以实际需求为准。']},
  paint(a,i){[0,1,2].forEach(n=>{let x=63+n*112;a.ellipse(x,94,n===i?30:23,n===i?25:20,0,n===i?'#b7ddca':'#edf2e8');a.t(x,100,['新建','处理中','已关闭'][n],14)});a.line(95,94,143,94);a.line(207,94,256,94);a.curve('M287 123 Q174 194 62 123','none');a.t(175,46,'点击操作，检查状态转移') }
 },
 'college-chemistry':{
  presets:['从零读起','非零初读数','较大耗量'],axes:['初读数（mL）','末读数（mL）'],options:[[0,1,2],[11,20,26]],start:[[0,1],[1,0],[2,2]],choices:['0.1000 mol/L','0.0500 mol/L','0.1200 mol/L'],ask:'按预设的两个刻度，选择 HCl 浓度。',
  calc(a,b){const d=b-a;return ['V(NaOH) = '+b.toFixed(2)+' − '+a.toFixed(2)+' = '+d.toFixed(2)+' mL','n(NaOH) = '+(d*.1000).toFixed(3)+' mmol','c(HCl) = '+(d*.1/20).toFixed(4)+' mol/L','本模型设 NaOH 为 0.1000 mol/L，HCl 取样 20.00 mL，理想等量点时二者物质的量之比为 1:1。']},
  paint(a,i,f){[i,f].forEach((v,k)=>{let x=97+152*k,y=56+v*2.6;a.line(x-14,45,x-14,147);a.line(x+14,45,x+14,147);for(let j=0;j<6;j++)a.line(x-14,56+j*13,x-7,56+j*13);a.curve('M'+(x-14)+' '+y+'q14 7 28 0','none');a.t(x,173,(k?'末 ':'初 ')+v.toFixed(2)+' mL',15)});a.t(173,29,'同一滴定管 · 两次读数')}
 },
 'general-chemistry':{
  presets:['B 少于平衡比例','恰达平衡','B 多于平衡比例'],axes:['A 的浓度（相对单位）','B 的浓度（相对单位）'],options:[[1,2,3],[1,2,4]],start:[[0,0],[0,1],[0,2]],choices:['净向右','无净反应','净向左'],ask:'给定 K = 2，此刻净反应方向如何？',
  calc(a,b){const r=b/a,sg=r<2?'＜':r>2?'＞':'=';return ['Q = '+b+' / '+a+' = '+parseFloat(r.toFixed(3)),'Q '+sg+' K（K = 2）',r<2?'A 转为 B 的净趋势':r>2?'B 转为 A 的净趋势':'动态平衡，无净变化','A ⇌ B，等温、理想稀溶液。Q 采用无量纲活度比。判据不提供反应速率。']},
  paint(a,x,y){for(const [n,v] of [x,y].entries()){let left=73+n*137;a.rect(left,143-22*v,66,22*v,n?'#c89b60':'#75ae99');a.t(left+33,166,n?'B':'A');a.t(left+33,135-22*v,String(v))}a.line(43,143,306,143);a.t(175,31,'混合时刻的相对浓度')}
 }};
const m=models[name];if(!m)return;
let stage=0,values=[],picked=-1,log='';const doc=document,el=(tag,txt)=>{let e=doc.createElement(tag);if(txt)e.textContent=txt;return e},btn=(txt,cb)=>{let b=el('button',txt);b.type='button';b.onclick=cb;return b};
const presets=m.presets.map((s,i)=>{let b=btn(s,()=>reset(i));q('#controls').append(b);return b});
let opt=[];
if(m.axes){const axes=el('div');axes.className='lab-knobs';q('#controls').after(axes);m.axes.forEach((label,j)=>{const l=el('label'),sel=el('select');sel.setAttribute('aria-label',label);l.append(el('span',label),sel);m.options[j].forEach(v=>{let op=el('option',String(v));sel.append(op)});sel.onchange=()=>{values[j]=sel.selectedIndex;picked=-1;log='';render()};opt.push(sel);axes.append(l)})}
const field=el('fieldset'),legend=el('legend',m.ask);field.append(legend);q('.scene').before(field);
const ans=m.choices.map((v,n)=>{const b=btn(v,()=>{let old=stage;picked=n;if(name==='software-engineering'){if(stage===n){stage=(stage+1)%3;log='允许：'+m.presets[old]+' → '+v+' → '+m.presets[stage]+'。'}else log='拒绝：'+m.presets[old]+' 不接受「'+v+'」，状态保持。'}render()});field.append(b);return b});
const svg=q('#lab-plot'),shape=(k,p,t)=>{let a=doc.createElementNS(ns,k);Object.entries(p).forEach(([k,v])=>a.setAttribute(k,String(v)));if(t!==undefined)a.textContent=t;svg.append(a)};
const a={line:(x1,y1,x2,y2)=>shape('line',{x1,y1,x2,y2,stroke:'#537568','stroke-width':2}),ellipse:(cx,cy,rx,ry,r,fill='#9ab6a3')=>shape('ellipse',{cx,cy,rx,ry,transform:'rotate('+r+' '+cx+' '+cy+')',fill,stroke:'#446a59'}),t:(x,y,t,size=16)=>shape('text',{x,y,'text-anchor':'middle',fill:'#264d3e','font-size':size},t),rect:(x,y,width,height,fill)=>shape('rect',{x,y,width,height,fill}),curve:(d,fill)=>shape('path',{d,fill,stroke:'#688265','stroke-linecap':'round','stroke-width':2})};
function reset(i){stage=i;values=m.start?m.start[i].slice():[];picked=-1;log='';render()}
function render(){const vs=m.axes?values.map((n,j)=>m.options[j][n]):[stage],r=m.calc(...vs);
 let expected=stage;if(name==='general-chemistry'){let v=vs[1]/vs[0];expected=v<2?0:v>2?2:1}
 if(name==='physics-experiment'){expected=[.2,.02,-.01].findIndex(v=>Math.abs(v-vs[1]/vs[0])<1e-9)}
 if(name==='college-chemistry'){expected=[.1,.05,.12].findIndex(v=>Math.abs(v-(vs[1]-vs[0])*.1/20)<1e-9)}
 const custom= m.start&&!m.start[stage].every((x,j)=>values[j]===x);
 presets.forEach((b,n)=>b.setAttribute('aria-pressed',String(n===stage&&!custom)));opt.forEach((sel,j)=>sel.selectedIndex=values[j]);ans.forEach((b,n)=>{b.disabled=expected===-1;b.setAttribute('aria-pressed',String(n===picked))});
 const table=q('#lab-readings');table.replaceChildren(...r.slice(0,3).map((v,j)=>{let div=el('div');div.append(el('dt',['观察','换算 / 依据','结果'][j]),el('dd',v));return div}));
 q('#lab-note').textContent=r[3];svg.replaceChildren();m.paint(a,...vs);svg.setAttribute('aria-label',r.slice(0,3).join('；'));
 q('#lab-answer').textContent=log||(expected===-1?'自定条件：结果显示在图旁。选一组预设可继续自测。':picked===-1?'先尝试，再核对依据。':picked===expected?'判断正确。'+r[3]:'再想一步：'+r[0]+'。');
}
reset(0);LabWorkspace.mount(()=>({stage,values,picked,log}),d=>{if(!Number.isInteger(d.stage)||d.stage<0||d.stage>2||!Array.isArray(d.values)||d.values.length!==opt.length||!d.values.every((v,i)=>Number.isInteger(v)&&v>=0&&v<m.options[i].length)||!Number.isInteger(d.picked)||d.picked< -1||d.picked>2)return;stage=d.stage;values=d.values.slice();picked=d.picked;log=typeof d.log==='string'?d.log.slice(0,90):'';render()});
})();
