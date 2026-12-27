/* Course-specific teaching cases. No external data, scoring or uploads. */
(() => {
'use strict';
const slug=document.body.dataset.course,one=s=>document.querySelector(s),ns='http://www.w3.org/2000/svg';
const cases={
 'college-chinese':{
 labels:['直接写事','取物作比','先物后情'], choices:['赋','比','兴'], kind:'主要手法',desc:'以下文字都是本站自拟例句，并非《诗经》原句；只判断本例组织语言的主要方式。',
 rows:[
 ['我理好行囊，送你到桥头。','我与行人','理好、送到，直接叙事','赋：径直铺陈离别的行动。没有借另一事物建立相似关系。'],
 ['一缕牵挂，像衣袖上抽不尽的线。','牵挂与丝线','绵延不断，构成类似','比：以丝线比牵挂。证据是二者共享的绵延感，不是只因句里出现“像”。'],
 ['桥下芦花白，送君又一秋。','芦花先入眼，送别随后出现','起笔之物引出所咏之事','兴：先写芦花，后引送别。物与情可以相通，但此处不必把芦花和人逐项配对。']]},
 'college-english':{
 labels:['Because','Although','If'], choices:['原因','让步','条件'], kind:'分句关系',desc:'先读两句之间的关系再作判断。例句和译文为本站原创，不是教材原句。',
 rows:[
 ['Because it rained, we stayed inside.','it rained','we stayed inside','原因：雨已发生，说话人把它作为留在屋里的理由。'],
 ['Although it rained, we went outside.','it rained','we went outside','让步：雨已发生，但出门这一结果违背通常预期，不能译作“因为下雨”。'],
 ['If it rains, we will stay inside.','it rains','we will stay inside','条件：并未断言下雨；下雨是将来留在室内的条件。']]},
 'foreign-literature':{
 labels:['争执以后','丧友以后','请求归还'], choices:['退出战斗','重返战场','归还遗体'],kind:'观察到的行动',desc:'按作品中的转折切换场景。下面是情节转述，不是引文。先推断人物的选择，再对照行动。',
 rows:[
 ['阿伽门农夺走战利品，阿基琉斯认为自身荣誉受损。','冲突对象：阿伽门农','荣誉被侵犯','退战是第一次愤怒的行动后果。开篇的敌对对象不是赫克托耳。'],
 ['帕特罗克洛斯被杀，阿基琉斯悲痛。','复仇对象：赫克托耳','动机发生转向','重返战场针对友人之死。两次愤怒是两段不同的人物关系，而不是一条不变的愤怒强度曲线。'],
 ['普里阿摩斯来到营中，请求带回儿子的遗体。','请求者：普里阿摩斯','共同的丧失被看见','归还赫克托耳遗体，为悼亡留下空间。作品在葬礼结束，并非在此叙述攻破特洛伊。']]},
 'management':{
 labels:['进厂检验','在线抽检','退货复盘'], choices:['前馈控制','现场控制','反馈控制'],kind:'控制类型',desc:'同一批订单，分清干预的时点和仍可改变的对象。本例为自拟流程，不代表所有企业的管理制度。',
 rows:[
 ['开工前发现来料尺寸超差。','本批原料','进入生产前退换','前馈控制：在偏差进入生产之前处理输入。'],
 ['本批尚在机台上，抽样发现连续偏大。','本批在制品','当班调整机器再测','现场控制：正在进行的活动仍可调整，不必等整批完工。'],
 ['订单已交付，根据退货记录修改下批检验规则。','已交付的结果','用于后续批次改进','反馈控制：利用事后结果修正未来行动。它不能使已经发生的偏差从未发生。']]},
 'organizational-behavior':{
 labels:['缺少把握','难以兑现','奖励无吸引力'],choices:['期望 E','工具性 I','效价 V'],kind:'需要追问的环节',desc:'单结果简化模型 M = E × I × V。参数为教学设定，不是对员工的实测；这里只演示非负值。',
 rows:[
 ['奖励很受欢迎，也能兑现，但员工认为任务力所不及。','E=0.2，I=1，V=1','0.2 × 1 × 1 = 0.2','优先了解努力能否换成绩效，例如是否缺培训和资源；不必先加大奖励。'],
 ['员工有把握也想获奖，但认为绩效不会决定是否发奖。','E=1，I=0，V=1','1 × 0 × 1 = 0','问题是绩效与奖励的联系。先核对规则和兑现，不是简单归于个人“不上进”。'],
 ['胜任任务，达标也会发奖，但奖品本人无意获得。','E=1，I=1，V=0','1 × 1 × 0 = 0','该结果对他没有吸引力，但不表示没有其他工作动机。单个结果的模型不能代替访谈和观察。']]}
};
const c=cases[slug];if(!c)return;
const colors=['#196552','#9c4d22','#3c5976'];let i=0,selected=[-1,-1,-1];
one('#lab-note').textContent=c.desc;
const challenge=document.createElement('fieldset');const legend=document.createElement('legend');legend.textContent='先做判断：'+c.kind;challenge.append(legend);
const stage=document.createElement('p');stage.className='case-text';one('#controls').after(stage);one('.scene').before(challenge);
const makeBtn=(title,handler)=>{const b=document.createElement('button');b.type='button';b.textContent=title;b.onclick=handler;return b;};
const scenario=c.labels.map((name,n)=>{const b=makeBtn(name,()=>{i=n;render()});one('#controls').append(b);return b});
const check=c.choices.map((name,n)=>{const b=makeBtn(name,()=>{selected[i]=n;render()});challenge.append(b);return b});
const svg=one('#lab-plot'),add=(tag,props,words)=>{const e=document.createElementNS(ns,tag);for(const k of Object.keys(props))e.setAttribute(k,props[k]);if(words)e.textContent=words;svg.append(e);return e;};
const txt=(x,y,s,fill='#24483b',size=14)=>add('text',{x,y,fill,'font-size':size,'text-anchor':'middle'},s);
function paint(){
 svg.replaceChildren();const ink=colors[i],p=(d,color=ink,w=2)=>add('path',{d,stroke:color,'stroke-width':w,fill:'none','stroke-linecap':'round','stroke-linejoin':'round'});
 if(slug==='college-chinese'){
   const a=82,b=261;txt(a,48,['人物','丝线','芦花'][i]);txt(b,48,['行动','牵挂','送别'][i]); p('M53 86q29-23 57 0t57 0',i===0?'#bcc9be':ink);p(i===0?'M75 112H265':i===1?'M74 108h190m-190 8h190':'M75 116c66 37 110 36 188-23');p('M248 100l16 10-16 8');txt(175,165,['直陈','相似','引出'][i],ink,18);
 }else if(slug==='college-english'){
   txt(175,49,['because','although','if'][i],ink,26);p('M37 87h114v22H37zM199 87h114v22H199z','#8a9b90',1.5);p('M152 98h45m-9-5l9 5-9 5');txt(95,104,i===2?'it rains':'it rained');txt(256,104,i===1?'we went outside':i===2?'we will stay':'we stayed');txt(175,151,['解释主句','与预期相反','给出前提'][i],ink,17);
 }else if(slug==='foreign-literature'){
   p('M44 128Q100 33 175 90t131-40','#a0b0a6');const pts=[[47,124],[174,89],[303,54]];pts.forEach(([x,y],n)=>{add('circle',{cx:x,cy:y,r:i===n?9:4,fill:i===n?ink:'#a0b0a6'});txt(x,y+29,['争执','丧友','哀求'][n],i===n?ink:'#58645f')});txt(175,178,'叙事节点；纵向位置不表示强度','#566960',12)
 }else if(slug==='management'){
   p('M38 99H313m-11-7l11 7-11 7','#91a398');['输入','活动','结果'].forEach((t,n)=>{let x=63+110*n;add('circle',{cx:x,cy:99,r:i===n?18:9,fill:i===n?ink:'#a7b6aa'});txt(x,149,t,i===n?ink:'#52645a',17)});txt(175,53,'一批订单的时间线',ink,17)
 }else{
   const vs=[[.2,1,1],[1,0,1],[1,1,0]][i];vs.forEach((v,n)=>{let x=62+112*n;p('M'+(x-28)+' 138h56','#647b6e');add('rect',{x:x-17,y:136-76*v,width:34,height:Math.max(2,76*v),fill:v===1?'#a8beb0':ink});txt(x,Math.min(123,125-76*v),String(v),ink,16);txt(x,164,['E','I','V'][n])})
 }
 svg.setAttribute('aria-label',c.labels[i]+'：'+c.rows[i][1]+'；'+c.rows[i][2]);
}
function render(){const [prompt,signal,consequence,why]=c.rows[i];stage.textContent=prompt;
 scenario.forEach((b,n)=>b.setAttribute('aria-pressed',String(n===i)));check.forEach((b,n)=>b.setAttribute('aria-pressed',String(n===selected[i])));
 const rows=[['场景',c.labels[i]],['线索',signal],['关系',consequence]];one('#lab-readings').replaceChildren(...rows.map(([k,v])=>{const n=document.createElement('div'),dt=document.createElement('dt'),dd=document.createElement('dd');dt.textContent=k;dd.textContent=v;n.append(dt,dd);return n}));paint();
 one('#lab-answer').textContent=selected[i]<0?'先选一个判断，再看依据。':selected[i]===i?'判断正确。'+why:'再想一步：'+signal+'。你可以改选，不会丢失本次进度。';
}
render();LabWorkspace.mount(()=>({i,answers:selected.slice()}),m=>{if(LabWorkspace.integer(m.i,0,2)&&Array.isArray(m.answers)&&m.answers.length===3&&m.answers.every(v=>LabWorkspace.integer(v,-1,2))){i=m.i;selected=m.answers.slice();render()}});
})();
