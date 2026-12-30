(() => {
'use strict';
const $=s=>document.querySelector(s), $$=s=>Array.from(document.querySelectorAll(s)), root=$('#main');
const icons={
 book:'M12 6Q8 3 2 4v15q6-1 10 2 4-3 10-2V4q-6-1-10 2v15',
 clock:'M21 12a9 9 0 1 1-18 0 9 9 0 0 1 18 0ZM12 7v5l3 2',
 pen:'m15 5 4 4m-3-5 1.5-1.5a1.4 1.4 0 0 1 2 0l2 2a1.4 1.4 0 0 1 0 2L9 19l-5 1 1-5ZM13 21h8',
 search:'M17 10a7 7 0 1 1-14 0 7 7 0 0 1 14 0ZM15.2 15.2 21 21',
 mark:'M5 4a1.5 1.5 0 0 1 1.5-1.5h11A1.5 1.5 0 0 1 19 4v17l-7-4.5L5 21Z',
 shelf:'M3 4v16M8 4v16m4-15 4-1 5 15-4 1z',
 scroll:'M6 3h13a2 2 0 0 1 2 2v3h-4M5 16V5a2 2 0 0 1 2-2M2 16h12v2a2 2 0 0 0 4 0V5a2 2 0 0 1 2-2M2 16v2a2 2 0 0 0 2 2h12M8 8h6m-6 4h5',
 lines:'M6 2.5h9l4 4v14a1 1 0 0 1-1 1H6a1 1 0 0 1-1-1v-17a1 1 0 0 1 1-1Zm8 0v5h5M8.5 11h7m-7 3.5h7m-7 3.5h4',
 list:'M8 5h13M8 12h13M8 19h13M3 5h.5M3 12h.5M3 19h.5',
 close:'M5 5l14 14M19 5 5 19',check:'m4 12 5 5L20 6',
 star:'m12 2 3 6.5 7 .8-5.2 5 1.4 7-6.2-3.6-6.2 3.6 1.4-7-5.2-5 7-.8Z',
 eye:'M2 12Q12-3 22 12 12 27 2 12Zm13 0a3 3 0 1 1-6 0 3 3 0 0 1 6 0Z',
 edit:'M10 4H4a1 1 0 0 0-1 1v15a1 1 0 0 0 1 1h15a1 1 0 0 0 1-1v-6M16 5l3 3m-11 8 1-4L18 3l3 3-9 9Z',
 timer:'M20 14a8 8 0 1 1-16 0 8 8 0 1 1 16 0M9 2h6m-3 0v4m6 2 2-2m-8 8 3-4',
 grid:'M3 3h7v7H3zM14 3h7v7h-7zM3 14h7v7H3zM14 14h7v7h-7z',
 print:'M6 9V3h12v6m-12 9H3V9h18v9h-3M6 14h12v7H6zM17 12h1'
};
const ic=k=>'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="'+icons[k]+'"/></svg>';
$$('[data-icon]').forEach(el=>el.insertAdjacentHTML('afterbegin',ic(el.dataset.icon)));
const esc=x=>String(x??'').replace(/[&<>"']/g,a=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[a]));
const getT=id=>chapters.find(c=>c.id===id), getQ=id=>bank.find(q=>q.id===id);
const key='study-shelf:china-history-ii:v1';
let st={bookmarks:[],done:[],read:[],drafts:{},mocks:{},quick:{},rush:[],reviews:[],last:''};
try{Object.assign(st,JSON.parse(localStorage.getItem(key)||'{}'))}catch{$('#storageNotice').hidden=false}
window.addEventListener('storage',e=>{
 if(e.key!==key||!e.newValue)return;
 try{Object.assign(st,JSON.parse(e.newValue))}catch{return}
 if(!document.hasFocus()&&page!=='q'&&page!=='exam'&&page!=='topic')render(true);
});
function save(){try{localStorage.setItem(key,JSON.stringify(st))}catch{$('#storageNotice').hidden=false}}
function toggle(arr,id){const n=arr.indexOf(id);if(n<0)arr.push(id);else arr.splice(n,1);save()}
let toastID,approval;
function toast(text){const node=$('#toast');node.textContent=text;node.hidden=false;clearTimeout(toastID);toastID=setTimeout(()=>node.hidden=true,1800)}
function ask(title,text,ok,fn){$('#confirmTitle').textContent=title;$('#confirmText').textContent=text;$('#approve').textContent=ok;approval=fn;$('#confirmBox').showModal()}
$('#approve').onclick=()=>{$('#confirmBox').close();approval?.()};
const checked=(arr,id)=>arr.includes(id);
const mark=(id,label='')=>`<button class="mark ${checked(st.bookmarks,id)?'on':''}" data-act="mark" data-id="${id}" aria-label="${checked(st.bookmarks,id)?'取消收藏':'收藏'}${esc(label)}" title="收藏或取消收藏" aria-pressed="${checked(st.bookmarks,id)}">${ic('mark')}</button>`;
const tick=()=>`<span class="tick">${ic('check')}</span>`;
const title=(name,link='',url='',icon='')=>`<div class="sectiontitle"><h2>${name}</h2>${link?`<a href="#${url}">${icon?ic(icon):''}${link}</a>`:''}</div>`;
const crumbs=links=>`<div class="crumb"><a href="#overview">课程首页</a>${links.map(([s,l])=>`<i>/</i>${l?`<a href="#${l}">${s}</a>`:`<span>${s}</span>`}`).join('')}</div>`;
function heading(name,desc,links=[],extra=''){
 return `${crumbs([...links,[name]])}<div class="heading"><h1>${name}</h1>${extra}</div>${desc?`<p class="desc">${desc}</p>`:''}`;
}
const wrap=(body,narrow=false)=>`<div class="wrap shell${narrow?' narrow':''}">${body}</div>`;
const btn=(to,label,icon='',secondary=false)=>`<a class="btn ${secondary?'ghost':''}" href="#${to}">${icon?ic(icon):''}${label}</a>`;
const button=(act,label,icon='',cls='',id='')=>`<button type="button" class="btn ${cls}" data-act="${act}" data-id="${id}">${icon?ic(icon):''}${label}</button>`;
const secLabel=['term','material','short','essay'];
function scorebar(){
 return `<div class="wrap structure"><div class="examlabel"><strong>试卷结构</strong><span>闭卷 · 满分 100 分</span></div>${secLabel.map(k=>{
 const f=forms[k];return `<a class="metric ${k}" href="#practice/${k}"><span class="badgeicon">${ic(f.icon)}</span><span><b>${f.label}</b><small>${f.score} 分 × ${f.count} 题</small></span><strong>${f.score*f.count}<em>分</em></strong></a>`;
 }).join('')}</div>`;
}
function topicCard(c,i){return `<article class="chapter"><a href="#topic/${c.id}"><div class="art"><div class="ill ill${i}"></div></div>
  <div class="chaptertext"><div class="years">${c.time.replace(' / ','　·　')}</div><h3>${c.name}${checked(st.read,c.id)?tick():''}</h3><p>${c.key}</p></div></a>${mark(c.id,c.name)}</article>`}
function qrow(q,details=true){
 const c=getT(q.topic);
 return `<div class="qrow"><a href="#q/${q.id}"><span class="rowtitle">${checked(st.done,q.id)?tick():''}${q.title}</span>${details?`<span class="rowdesc">${c.name} <i></i> ${q.tag||forms[q.kind].label}${st.drafts[q.id]?.trim()?' <i></i> 已作答':''}${checked(st.reviews,q.id)?' <i></i> 待复习':''}</span>`:''}</a>${mark(q.id,q.title)}</div>`;
}
function progress(){
 return Object.entries(forms).map(([k,f])=>{
 const a=bank.filter(q=>q.kind===k),n=a.filter(q=>checked(st.done,q.id)).length;
 return `<a class="prog" href="#practice/${k}"><span>${f.label}</span><progress value="${n}" max="${a.length}"></progress><small>${n} / ${a.length}</small></a>`;
 }).join('');
}
function home(){
 const last=getQ(st.last)||getT(st.last);
 return `<div class="banner"><div class="wrap"><div class="hero">
 <div class="period"><span></span>1840 <b></b> 1911</div>
 <h1>中国近代史<span class="seal">晚清</span></h1>
 <p>从鸦片战争到清末新政</p>
 <div class="actions">${btn('rush','30 分钟急救','clock')}${btn('practice/essay','论述题专练','pen',true)}</div>
 </div></div></div>
 <div class="structurewrap">${scorebar()}</div>
 <div class="wrap overview">
 ${title('重点章节','全部 9 讲','chapters','list')}
 <div class="chaptergrid">${chapters.slice(0,4).map(topicCard).join('')}</div>
 <div class="twocol">
 <section>${title('论述题预测','全部 8 题','practice/essay','pen')}<div class="panel rows">${bank.filter(q=>q.kind==='essay').slice(0,4).map(q=>qrow(q)).join('')}</div></section>
 <section>${title('复习进度','我的复习','mine','mark')}<div class="panel progbox"><div class="bigstat"><b>${st.done.length}</b> / ${bank.length} 题已掌握</div>${progress()}
 ${last?`<a class="resume" href="#${last.kind?'q':'topic'}/${last.id}">${ic('book')}<span>继续上次 · ${last.name||last.title}</span></a>`:btn('exam','开始闭卷模拟','timer',true)}</div></section></div>
 <div class="homefoot">${btn('treaties','条约对照表','scroll',true)}${btn('reading','书目与学术史','book',true)}</div></div>`;
}
const lectureRoute=l=>'topic/'+l[2]+(l[0]===4?'/second':'');
function all(){
 return wrap(heading('章节精讲','按课件顺序复习九讲。两次鸦片战争放在同一专题，方便对照条约。',[],btn('treaties','条约对照','scroll',true))+
 `<div class="panel timeline">${lectures.map(l=>`<a href="#${lectureRoute(l)}"><span class="lt">第 ${l[0]} 讲</span><div><b>${l[1]}${chapters.slice(0,4).some(c=>c.id===l[2])?'<em class="tag red">重点</em>':''}</b><p>${l[5]}</p></div><small>教材 ${l[4]} 页</small></a>`).join('')}</div>
 <p class="fine">讲次沿用课件编号。本次资料含第 2 至 9 讲及第 11 讲。教材均指马工程《中国近代史》第二版上册的印刷页码。</p>`);
}
function booklist(c){
 return `<div class="booklist">${c.books.map(([who,n,p,a])=>`<div><b>${who}《${n}》</b><small>第 ${p.replace(' · ',' 讲 · 第 ')} 页</small><p>${a}</p></div>`).join('')}</div>`;
}
const switcher=(c)=>`<nav class="sidenav" aria-label="选择专题"><h3>复习专题</h3>${chapters.map(t=>`<a href="#topic/${t.id}" ${t.id===c.id?'aria-current="page"':''}>${t.name}${checked(st.read,t.id)?tick():''}</a>`).join('')}<a href="#treaties">条约对照表</a></nav>`;
function lesson(c){
 const qs=bank.filter(q=>q.topic===c.id),a=st.quick[c.id];
 return wrap(crumbs([['章节精讲','chapters'],[c.name]])+`<div class="reader">${switcher(c)}
 <div class="lesson"><div class="kicker">${c.lect}　·　${c.time}</div>
 <div class="heading"><h1>${c.name}</h1>${mark(c.id,c.name)}</div>
 <p class="source">教材第 ${c.page} 页　/　课件${c.slides}</p>
 <section class="lead"><h2>${c.question}</h2><p>${c.intro}</p></section>
 <div class="jumps"><button data-jump="details">知识梳理</button><button data-jump="discuss">学术史问题</button><button data-jump="quiz">随堂自测</button><button data-jump="drill">本章练习 (${qs.length})</button></div>
 <article class="prose" id="details">${c.points.map(([k,s],n)=>`<section id="point${n}"><h2>${k}</h2><p>${s}</p></section>`).join('')}</article>
 ${c.id==='war'||c.id==='jiawu'||c.id==='boxer'?btn('treaties','查看六组条约对照','scroll',true):''}
 <section class="debate" id="discuss"><div class="kicker">学术史问题</div><h2>${c.debate[0]}</h2><p>${c.debate[1]}</p><details><summary>结合课件推荐书目</summary>${booklist(c)}</details></section>
 <section class="panel quiz" id="quiz"><span class="kicker">随堂自测</span><h3>${c.quiz[0]}</h3>
 ${c.quiz[1].map((x,n)=>`<button data-act="quick" data-id="${c.id}" data-choice="${n}" class="${a===n?(a===c.quiz[2]?'right':'wrong'):''}">${'ABC'[n]}　${x}</button>`).join('')}
 <div role="status">${a!=null?`<p><b>${a===c.quiz[2]?'答对了。':'再想一想。'}</b>${c.quiz[3]}</p>`:''}</div></section>
 <div class="actions">${button('read',checked(st.read,c.id)?'已读完本章':'标记本章已读','check',checked(st.read,c.id)?'ghost':'',c.id)}${btn('chapters','全部章节','list',true)}</div>
 <section id="drill">${title('本章练习')}<div class="panel rows">${Object.keys(forms).map(k=>qs.filter(q=>q.kind===k).map(q=>qrow(q)).join('')).join('')}</div></section></div></div>`);
}
function compare(){
 return wrap(heading('条约对照表','先按时间复述，再核对条款。每组记住一项容易混淆的区别。',[['章节精讲','chapters']],button('print','打印','print','ghost'))+
 `<div class="panel treaties">${treaties.map(([year,t,w,n])=>`<section><div class="year">${year}</div><div><h3>${t}</h3><p>${w}</p><div class="note">${n}</div></div></section>`).join('')}</div>
 <div class="actions">${btn('q/s2','试答两次战争比较题','pen')}${btn('q/e5','练习条约体系论述题','pen',true)}</div>`,true);
}
function reading(){
 return wrap(heading('书目与学术史','挑一个争议，找一条能支持判断的史料，再问它还缺少什么证据。下列书目选自课件，所附问题供答题构思。')+
 `<div class="jumps readerjumps">${chapters.map(c=>`<button data-jump="book-${c.id}">${c.name}</button>`).join('')}</div>
 ${chapters.map(c=>`<section class="panel bookgroup" id="book-${c.id}"><div class="kicker">${c.name}　·　教材 ${c.page} 页</div><h2>${c.debate[0]}</h2><p>${c.debate[1]}</p>${booklist(c)}<a class="textlink" href="#topic/${c.id}">回到本章精讲</a></section>`).join('')}
 <section class="sources"><h2>资料与编写说明</h2><p>依据闭卷题型笔记、《中国通史Ⅱ》九份课件和马工程《中国近代史》第二版上册整理。教材页码为书内页码，PDF 页序比正文页码多 12。重点核对了教材目录、条约条款、企业制度、公车上书、变法失败及义和团等相关正文。</p>
 <p>课件共 1,023 张幻灯片，按讲次选取重点和史料。页码从各讲封面起算，短引保留原用字，连续片段略去版面换行。书名、作者按课件整理，导读提供问题线索，不代作作者原话。原始课件和教材不在线分发。</p>
 <p>题型与分值按笔记编排。练习、题目拆分、示范作答、字数和自评标准均为学习建议，预测仅供练习，实际命题与评分以课程要求为准。插图为生成的情境示意，不作史料。作答与收藏保存在本浏览器中。</p>
 <a class="textlink" href="#chapters">对照各讲和教材页码</a></section>`,true);
}
const routeFilter=t=>getT(t)?t:'all';
function writingGuide(kind){
 const guides={
  essay:['论述题预测与审题示例',[
   ['怎么选题','依照四个重点章节和课件中的争议，每章拟两题。建议先练开端、洋务评价、变法失败、扶清灭洋四题，再做比较和史料分析。预测用于训练，实际命题以考试为准。'],
   ['传统问法 · 试述洋务运动的内容和影响','按军工、民业、教育外交组织材料。每一项各举一例，把企业名称和它解决的问题连起来。结尾评价成效与限制。'],
   ['认识问法 · 如何看待“甲午战败证明洋务毫无成效”','先圈“毫无”，明确要检验的判断。承认军事目标受挫，再用产业和人才的延续解释为何不能一概否定。'],
   ['材料问法 · 根据倭仁与奕訢奏折，讨论自强道路','提取“人心”和“算学”，先比较两者的因果判断，再联系同文馆及军工实践。最后指出奏折能说明主张，尚需办学记录检验成效。'],
   ['篇幅怎么分','可用约 60 字亮明判断，约 300 字写三层论证，约 100 字辨析史料或反例，最后约 40 字回答题眼。若题干另有限制，优先遵守题干。']
  ]],
  short:['四点怎样写完整',[
   ['第一句先回答','问洋务何以兴办民业，直接点明军工需求、市场竞争与财政压力。'],
   ['一条史实接一层解释','只写“轮船招商局”仍是名词。补上“承接漕运、与外商轮船争夺货源”，才回答了为什么要办。']
  ]],
  material:['从原词到答案',[
   ['先标说话人','奏折在提出建议，上谕在表达决定，口述在回忆经验。它们对同一事件能证明的内容不同。'],
   ['再接课内史实','圈“人心”和“技艺”，概括倭仁的担忧。用同文馆增设天文算学定位争论，再解释它牵动的是选才标准和国家自强道路。']
  ]],
  term:['大尺度和中尺度怎么区分',[
   ['大尺度 · 一场运动','先报年代与主体，再写目标、两项代表举措及总体影响。用“洋务运动”练习。'],
   ['中尺度 · 一项制度','把笔墨放在独特机制上。如“官督商办”要写谁出资、谁经营、谁监督，再举企业实例。']
  ]]
 };
 const [name,blocks]=guides[kind];
 return `<details class="method"><summary>${name}</summary>${blocks.map(([k,x])=>`<section><b>${k}</b><p>${x}</p></section>`).join('')}</details>`;
}
function practice(kind,filter){
 const f=forms[kind],hits=bank.filter(q=>q.kind===kind),listed=hits.filter(q=>filter==='all'||filter===q.topic);
 const groups=chapters.filter(c=>hits.some(x=>x.topic===c.id));
 const selected=filter==='all'||groups.some(c=>c.id===filter);
 if(!selected)return practice(kind,'all');
 return wrap(heading('题型专练','按题型或章节选择练习。先独立作答，再对照得分点。',[],btn('exam','模拟考场','timer',true))+
 `<nav class="tabs" aria-label="题型">${Object.entries(forms).map(([k,v])=>`<a href="#practice/${k}/${filter}" ${k===kind?'aria-current="page"':''}>${ic(v.icon)}${v.label}<small>${bank.filter(q=>q.kind===k).length}</small></a>`).join('')}</nav>
 <div class="coach"><b>每题 ${f.score} 分　·　建议${f.size}</b><p>${f.why}</p>${writingGuide(kind)}</div>
 <div class="filters"><span>共 ${listed.length} 道${f.label}</span><select aria-label="按专题筛选" id="topicFilter" data-kind="${kind}"><option value="all">全部专题</option>${groups.map(c=>`<option value="${c.id}" ${filter===c.id?'selected':''}>${c.name}</option>`).join('')}</select></div>
 <div class="panel rows bankrows ${kind==='term'?'terms':''}">${listed.map(q=>qrow(q)).join('')}</div>`,true);
}
function questionStem(q){
 return `<h2 class="qtitle">${q.title}</h2>
 ${q.quotes?`<div class="quotes">${q.quotes.map(([l,p,source,txt],i)=>`<blockquote><span>材料${'一二三'[i]}</span><p>${txt}</p><cite>${source}　·　第 ${l} 讲第 ${p} 页</cite></blockquote>`).join('')}</div><p class="task">${q.task}</p>`:''}`;
}
function draft(q,data,exam=false){
 const val=data[q.id]||'';
 return `<div class="draft"><label for="draft-${q.id}">${exam?'作答':'我的作答'}<small>建议${forms[q.kind].size}</small></label>
 <textarea rows="${q.kind==='essay'?7:q.kind==='term'?3:5}" data-draft="${q.id}" data-exam="${exam?'yes':'no'}" id="draft-${q.id}" placeholder="${q.kind==='essay'?'先写中心判断，再列出史实和论证…':'在这里写下你的答案…'}">${esc(val)}</textarea>
 <div class="counter"><span>${$('#storageNotice').hidden?'仅在本浏览器保存':'暂存于本页'}</span><span><b>${val.replace(/\s/g,'').length}</b> 字</span></div></div>`;
}
const tipBox=q=>`<details class="hint"><summary>${q.kind==='material'?'读材料提示':q.kind==='term'?'易混提醒':'审题提示'}</summary><p>${q.tip}</p></details>`;
function answer(q){
 const essay=q.kind==='essay';
 return `<div class="answer"><div class="sectiontitle"><h3>${essay?'分段示范作答':'参考答案'}</h3><small>建议自评 · ${forms[q.kind].score} 分</small></div>
 ${essay?`<div class="outline"><b>行文顺序</b><p>${q.parts.map(p=>p[1]).join('　/　')}</p></div>`:''}
 ${q.parts.map(([v,name,txt])=>`<section class="answerpart"><h4>${name}<small>${v} 分</small></h4><p>${txt}</p></section>`).join('')}
 ${essay?`<aside class="advice"><b>学术史怎么用</b><p>${q.link}</p><b>容易失分</b><p>${q.pitfall}</p></aside>`:''}
 <div class="fine">课件${getT(q.topic).slides}　/　教材第 ${getT(q.topic).page} 页</div></div>`;
}
function stateButtons(q){
 const good=checked(st.done,q.id),review=checked(st.reviews,q.id);
 return `<div class="actions">${button('learn',good?'已掌握':'标记掌握','check',good?'selected':'ghost',q.id)}${button('review',review?'已加入待复习':'加入待复习','clock',review?'selected':'ghost',q.id)}</div>`;
}
function question(q){
 const f=forms[q.kind],group=bank.filter(x=>x.kind===q.kind),i=group.indexOf(q);
 return wrap(crumbs([['题型专练','practice/'+q.kind],[f.label,'practice/'+q.kind],[(i+1)+' / '+group.length]])+
 `<div class="panel qdetail"><div class="qhead"><span class="tag">${f.label} · ${f.score} 分</span><a href="#topic/${q.topic}">${getT(q.topic).name}</a>${q.tag?`<span class="qtag">${q.tag}</span>`:''}${mark(q.id,q.title)}</div>
 ${questionStem(q)}${draft(q,st.drafts)}${tipBox(q)}
 <details class="reveal"><summary>${ic('eye')}<span>查看参考答案与得分点</span><span>收起参考答案</span></summary>${answer(q)}</details>
 <div id="stateButtons">${stateButtons(q)}</div></div>
 <div class="actions between">${i?btn('q/'+group[i-1].id,'上一题','',true):''}${btn('practice/'+q.kind,'题目目录','list',true)}${i+1<group.length?btn('q/'+group[i+1].id,'下一题'):btn('mine','复习记录')}</div>
 <p class="fine">字数和分点分值为练习建议。章节页可查背景、易混点和相关书目。</p>`,true);
}
function mine(){
 const groups=[['待复习',st.reviews],['收藏',st.bookmarks],['作答草稿',Object.keys(st.drafts).filter(k=>st.drafts[k].trim())],['已掌握',st.done],['已读专题',st.read]];
 return wrap(heading('我的复习','记录仅保存在当前设备的浏览器内。模拟卷和单题练习分别保存。',[],btn('exam','模拟卷记录','timer',true))+
 `<section class="panel progbox"><div class="bigstat"><b>${st.done.length}</b> / ${bank.length} 题已掌握　·　已读 ${st.read.length} / ${chapters.length} 个专题</div>${progress()}</section>
 ${groups.map(([label,arr],i)=>`<details class="collection" ${i<=1?'open':''}><summary>${label} (${arr.length})</summary>${arr.length?`<div class="panel rows">${[...arr].reverse().map(id=>getQ(id)?qrow(getQ(id)):getT(id)?`<div class="qrow"><a href="#topic/${id}">${getT(id).name}</a>${mark(id,getT(id).name)}</div>`:'').join('')}</div>`:`<p>暂无记录。${['打开一道题，选择“加入待复习”。','点击章节或题目旁的书签即可收藏。','在单题练习中输入答案，草稿会保留在这里。','核对答案后可将题目标记为已掌握。','在每章末尾标记已读。'][i]}</p>`}</details>`).join('')}
 <div class="actions">${btn('practice/essay','进入题型专练','pen')}${btn('chapters','章节精讲','book',true)}</div>`,true);
}
const rushPlan=[
 ['0–3','先定时间线',[
 ['两次战争','1839 虎门销烟，1840 开战，1842《南京条约》，1843 通商章程与附约。1856 再战，1858《天津条约》，1860《北京条约》。'],
 ['三次应对','1861 总理衙门，1862 同文馆，1888 北洋海军成军。1894 甲午，1895《马关条约》，1898 百日维新。1900 庚子事变，1901《辛丑条约》与新政，1905 下诏停科举。']
 ],'treaties','核对条约'],
 ['3–17','背四个论述框架',[
 ['鸦片战争 · 转折有何限度','英国扩张与禁烟冲突引发战争。舰队机动把优势转化为对漕运的威胁。割地、五口、税则与司法特权使后果长期化。1840 是转折起点，内地社会变化有先后。','q/e1'],
 ['洋务 · 甲午能否否定一切','总理衙门和地方督抚办军工，军工需要煤、运输和人才，带动开平、招商局与新学。甲午说明统筹、更新和协同不足，但机器生产和知识积累继续存在。分防卫成效、社会变迁两把尺子。','q/e2'],
 ['戊戌 · 为何失败','甲午危机后，报刊学会扩大声势。光绪能发诏，难掌军政。裁冗触动官僚，改革密集而联盟不稳。告密与政变要核时序，不能靠一个传闻解释全部失败。京师大学堂仍在。','q/e3'],
 ['义和团 · 怎样评价','列强侵略提供大背景，梨园屯等教案解释怨气，灾荒说明时机，拳会解释动员。“扶清”争得部分支持也受制于朝廷，“灭洋”反侵略又伤及无辜。清廷由利用转向剿团。','q/e4']
 ],'practice/essay','八篇完整示范'],
 ['17–23','复述两道简答',[
 ['洋务为什么扩展到民业','原料燃料靠煤矿，运输联络靠轮船电报，开拓市场需同外商争利，官款不足便吸收商股。每一点都写一个需求和一种应对。','q/s3'],
 ['戊戌变法做了什么','政治上开言路、裁冗署，经济上鼓励工商，军事上用新法练兵，文教上改试策论、设京师大学堂。若问失败，再答军权、行政、同盟和利益调整。','q/s6']
 ],'practice/short','简答题清单'],
 ['23–27','读一句材料，写三层意思',[
 ['先找原词','第 5 讲第 92 页倭仁说“根本之图在人心，不在技艺”。抓“人心”和“技艺”，先说他强调礼义道德，怀疑师从外国人能否挽救国家。'],
 ['再补背景和边界','联系同文馆增设天文算学。奕訢等认为制造离不开算学，双方争的是如何选才与自强。奏折能说明立场，不能直接证明课程成效。']
 ],'q/m4','练一次材料题'],
 ['27–30','合上答案，口述两个名词',[
 ['大尺度 · 洋务运动','19 世纪 60—90 年代，奕訢、曾国藩、李鸿章等兴军工、办民业、练新军、设新学，以自强求富维护统治。开启早期现代化，未达整体富强。'],
 ['中尺度 · 东南互保','1900 年刘坤一、张之洞等督抚与外国领事方面约定分区保护商民产业，限制战火南扩，也显示中央对地方约束力下降。']
 ],'practice/term','练习全部名词']
];
function sprint(){
 return wrap(heading('30 分钟急救','优先保住两道论述题。按时间分段复述，每段结束后勾选。点开标题可以核对背诵要点。',[],button('print','打印','print','ghost'))+
 `<div class="timerbox"><span>${ic('clock')}<b id="left"></b></span><small id="pace"></small>${button('timer','开始计时','','small')}${button('resetTimer','重置','','ghost small')}</div>
 <div class="rushlist">${rushPlan.map(([time,t,items,url,cta],i)=>`<section id="rush${i}" class="panel rushitem"><div class="kicker">${time} 分钟</div><h2>${t}</h2>
 ${items.map(([k,x,u])=>`<details ${i===4?'':'open'}><summary>${k}</summary><p>${x}</p>${u?`<a href="#${u}" class="textlink">分段解析</a>`:''}</details>`).join('')}
 <div class="actions between"><label><input type="checkbox" data-rush="${i}" ${st.rush.includes(i)?'checked':''}> 已复述</label><a class="textlink" href="#${url}">${cta}</a></div></section>`).join('')}</div>
 <p class="fine">考前回想题目中的动词。问“如何评价”须交代标准，问“为何”须说明因果，问“比较”要用同一维度写两边。篇幅和用时按个人书写速度调整。</p>`,true);
}
const rest=()=>Math.max(0,st.end?Math.ceil((st.end-Date.now())/1000):st.left??1800);
const dur=n=>[Math.floor(n/60),n%60].map(x=>String(x).padStart(2,'0')).join(':');
const letter=i=>'甲乙丙丁'[i];
const scoreOf=m=>Object.values(m.scores||{}).reduce((v,x)=>v+Number(x),0);
function clock(){
 if($('#left')){
  const v=rest(),now=[3,17,23,27,30].findIndex(x=>v>1800-x*60);
  $('#left').textContent=dur(v);
  $('#pace').textContent=v?rushPlan[now][1]:'复述结束';
  $('[data-act="timer"]').textContent=!v?'再来一次':st.end?'暂停':v===1800?'开始计时':'继续';
  $$('.rushitem').forEach((n,i)=>n.classList.toggle('current',!!st.end&&i===now));
 }
 if($('#elapsed')){const m=st.mocks[$('#elapsed').dataset.n];$('#elapsed').textContent=dur(Math.max(0,Math.floor(((m.end||Date.now())-m.start)/1000)))}
}
setInterval(clock,1000);
function examList(){
 return wrap(heading('模拟考场','每套 100 分，按闭卷题型组卷，交卷前隐藏所有解析。计时只记录实际经过时间，不自动收卷。')+
 `<div class="examgrid">${papers.map((ids,i)=>{
 const m=st.mocks[i],num=ids.filter(id=>m?.drafts[id]?.trim()).length;
 return `<section class="panel mock"><div class="qhead"><h2>模拟卷 · ${letter(i)}</h2><span class="tag">${m?m.end?'已交卷':'作答中':'未开始'}</span></div>
 <p>名词解释 × 2　材料题 × 1<br>简答题 × 1　论述题 × 2</p>
 <strong>${m?.end?Object.keys(m.scores).length===6?'自评 '+scoreOf(m)+' / 100 分':'已自评 '+Object.keys(m.scores).length+' / 6 题':m?'已作答 '+num+' / 6 题':'6 题 · 100 分'}</strong>
 <div class="actions">${m?btn('exam/'+i,m.end?'查看与自评':'继续答题','lines'):button('start','开始作答','pen','',i)}${m?.end?button('restart','重做','','ghost',i):''}</div></section>`;
 }).join('')}</div><div class="fine">以上均为自编模拟练习。四套卷各用不同论述题，不代表命题预测。答题记录仅保存在当前浏览器。离开页面也会计时，交卷后停止。</div>`,true);
}
function updateScores(i){
 const m=st.mocks[i],n=Object.keys(m.scores).length;
 $('#score').textContent=n===6?'自评 '+scoreOf(m)+' / 100 分':'已评 '+n+' / 6 题 · 小计 '+scoreOf(m)+' 分';
}
function examPage(i){
 const m=st.mocks[i],paper=papers[i];
 if(!m||!paper)return examList();
 return wrap(crumbs([['模拟考场','exam'],['模拟卷 · '+letter(i)]])+
 `<div class="heading"><h1>模拟卷 · ${letter(i)}</h1><span class="tag">${m.end?'已交卷':'闭卷 · 100 分'}</span></div>
 <p class="desc">${m.end?'逐题核对参考答案，填写自己给出的分数。可把薄弱题加入待复习。':'六道题全部作答后交卷。先列提纲，再展开论证。'}</p>
 <div class="timerbox examtimer"><span>${ic('timer')}<b id="elapsed" data-n="${i}"></b></span><small id="score">${m.end?'':'已作答 '+paper.filter(id=>m.drafts[id]?.trim()).length+' / 6 题'}</small><div class="jumpnos">${paper.map((id,n)=>`<button data-jump="paper${n}" class="${(m.end?m.scores[id]!=null:m.drafts[id]?.trim())?'answered':''}" aria-label="定位第${n+1}题">${n+1}</button>`).join('')}</div></div>
 ${paper.map((id,n)=>{
 const q=getQ(id),f=forms[q.kind];
 return `<section id="paper${n}" class="panel paper"><div class="kicker">第 ${n+1} 题　·　${f.label}　${f.score} 分</div>
 ${questionStem(q)}
 ${m.end?`<div class="answeruser"><b>我的答案</b><p>${esc(m.drafts[id]||'未作答')}</p></div>${tipBox(q)}${answer(q)}
 <div class="actions between"><label class="scorebox">自评分 <input type="number" inputmode="numeric" step="1" data-score="${id}" min="0" max="${f.score}" placeholder="—" value="${m.scores[id]??''}"> / ${f.score}</label>
 ${button('review',checked(st.reviews,id)?'已加入待复习':'加入待复习','clock',checked(st.reviews,id)?'selected':'ghost',id)}</div>`:draft(q,m.drafts,true)}</section>`;
 }).join('')}
 <div class="actions">${m.end?btn('mine','查看待复习','mark'):button('submit','交卷并核对答案','check','',i)}${btn('exam','返回模拟考场','list',true)}</div>`,true);
}
function newPaper(i){
 st.mocks[i]={start:Date.now(),drafts:{},scores:{}};save();go('exam/'+i);
}
const corpus=[
 ['30 分钟急救','冲刺 计时 复习框架','rush','考前', ''],
 ['条约对照表',treaties.flat().join(' '),'treaties','速查',''],
 ...chapters.map(c=>[c.name,[c.time,c.intro,c.key,c.question,c.points.flat().join(' '),c.debate.join(' ')].join(' '),'topic/'+c.id,'章节',c.key]),
 ...chapters.flatMap(c=>c.books.map(([who,name,p,h])=>[who+'《'+name+'》',c.name+' '+h,'reading/'+c.id,'书目',c.name])),
 ...bank.map(q=>[q.title,[getT(q.topic).name,q.task,q.tip,q.quotes?.flat().join(' '),q.link,q.parts.flat().join(' ')].join(' '),'q/'+q.id,forms[q.kind].label,getT(q.topic).name])
];
const norm=s=>s.normalize('NFKC').toLowerCase().replace(/[\s《》“”·]/g,'');
function search(){
 const val=$('#query').value.trim(),words=val.split(/\s+/).map(norm).filter(Boolean);
 const hits=words.length?corpus.map(row=>{
 const t=norm(row[0]),b=norm(row[1]),k=norm(row[3]);
 const pts=words.map(w=>t===w?10:t.includes(w)?6:k.includes(w)?4:b.includes(w)?1:0);
 return [row,pts.every(Boolean)?pts.reduce((s,n)=>s+n,0):0];
 }).filter(x=>x[1]).sort((a,b)=>b[1]-a[1]).map(x=>x[0]):corpus.slice(0,6);
 $('#hits').innerHTML=`<div class="searchlabel">${words.length?hits.length+' 条结果':'常用入口'}</div>`+
 (hits.length?hits.map(([name,body,url,tag,hint])=>`<a href="#${url}"><span class="tag">${tag}</span><span>${name}${hint&&hint!==name?`<small>${hint}</small>`:''}</span></a>`).join(''):'<p>试试“甲午”“天文算学”或“公车上书”。</p>');
}
function openSearch(){$('#query').value='';search();$('#finder').showModal();$('#query').focus()}
$('#query').oninput=search;
$('#searchForm').onsubmit=e=>{e.preventDefault();$('#hits a')?.click()};
$$('dialog').forEach(d=>d.addEventListener('click',e=>{if(e.target===d)d.close()}));
document.addEventListener('keydown',e=>{
 if(e.key==='/'&&!e.ctrlKey&&!e.altKey&&!e.metaKey&&!e.target.matches('input,textarea,select')&&!$('dialog[open]')){e.preventDefault();openSearch()}
});
let page='',param='',sub='';
const jump=id=>document.getElementById(id)?.scrollIntoView({block:'start'});
function go(route){if(location.hash==='#'+route)render();else location.hash=route}
function render(keep=false){
 const y=scrollY;
 [page,param,sub]=location.hash.slice(1).split('/');
 let html,current='overview',focus='',q,c;
 switch(page){
 case 'chapters':html=all();current='chapters';break;
 case 'topic':
  c=getT(param);current='chapters';
  if(c){st.last=c.id;save();html=lesson(c);if(c.id==='war'&&sub==='second')focus='point4'}else html=all();break;
 case 'treaties':html=compare();current='chapters';break;
 case 'reading':html=reading();current='reading';if(getT(param))focus='book-'+param;break;
 case 'practice':html=practice(Object.hasOwn(forms,param)?param:'essay',routeFilter(sub));current='practice';break;
 case 'q':q=getQ(param);current='practice';if(q){st.last=q.id;save();html=question(q)}else html=practice('essay','all');break;
 case 'mine':html=mine();current='mine';break;
 case 'rush':html=sprint();current='rush';break;
 case 'exam':html=/^[0-3]$/.test(param)?examPage(+param):examList();current='exam';break;
 default:html=home();page='overview';
 }
 root.innerHTML=html;root.dataset.view=page;
 document.title=(q?.title||root.querySelector('h1')?.firstChild?.textContent||'中国近代史')+' · 中国通史Ⅱ｜复习书架';
 $$('#nav a,.tools a[href="#mine"]').forEach(a=>{
 const active=a.hash.split('/')[0]==='#'+current;
 if(active)a.setAttribute('aria-current','page');else a.removeAttribute('aria-current');
 });
 $$('dialog[open]').forEach(d=>d.close());
 if(page==='exam'&&/^[0-3]$/.test(param)&&st.mocks[param]?.end)updateScores(param);
 clock();
 if(!keep)root.focus({preventScroll:true});
 window.scrollTo(0,keep?y:0);if(!keep&&focus)requestAnimationFrame(()=>jump(focus));
}
document.addEventListener('click',e=>{
 const a=e.target.closest('a[href^="#"]');
 if(a&&a.hash!=='#main'&&!e.metaKey&&!e.ctrlKey&&!e.shiftKey&&!e.altKey){
  e.preventDefault();a.closest('dialog')?.close();go(a.hash.slice(1));return;
 }
 const jumpButton=e.target.closest('[data-jump]');if(jumpButton){jump(jumpButton.dataset.jump);return}
 const el=e.target.closest('[data-act]');if(!el)return;
 const id=el.dataset.id;
 switch(el.dataset.act){
 case 'search':openSearch();break;
 case 'close':el.closest('dialog').close();break;
 case 'print':$$('main details').forEach(d=>{if(!d.open){d.dataset.forprint='1';d.open=true}});window.print();break;
 case 'mark':
  toggle(st.bookmarks,id);
  if(page==='mine')render(true);
  else $$('[data-act=mark]').filter(b=>b.dataset.id===id).forEach(b=>{b.outerHTML=mark(id,getT(id)?.name||getQ(id)?.title)});
  toast(st.bookmarks.includes(id)?'已收藏，见「我的复习」':'已取消收藏');break;
 case 'quick':
  st.quick[id]=Number(el.dataset.choice);save();
  {const t=document.createElement('template');t.innerHTML=lesson(getT(id));$('#quiz').replaceWith(t.content.querySelector('#quiz'))}
  break;
 case 'read':toggle(st.read,id);render(true);toast(st.read.includes(id)?'已记录本章进度':'已取消已读');break;
 case 'review':
 case 'learn':{
  const good=el.dataset.act==='learn',arr=good?st.done:st.reviews,other=good?st.reviews:st.done;
  toggle(arr,id);if(arr.includes(id)&&other.includes(id))toggle(other,id);
  if(page==='q')$('#stateButtons').innerHTML=stateButtons(getQ(id));
  else {el.classList.toggle('selected',arr.includes(id));el.classList.toggle('ghost',!arr.includes(id));el.innerHTML=ic('clock')+(arr.includes(id)?'已加入待复习':'加入待复习')}
  toast(arr.includes(id)?(good?'已标记掌握':'已加入待复习'):'已取消标记');break}
 case 'timer':{
  const v=rest();
  if(st.end&&v>0){st.left=v;delete st.end}else st.end=Date.now()+(v||1800)*1000;
  save();clock();break}
 case 'resetTimer':delete st.end;st.left=1800;save();clock();break;
 case 'start':newPaper(+id);break;
 case 'restart':ask('重做模拟卷 · '+letter(+id),'将替换这套卷上一次的答案与自评分，其他练习记录会保留。','确认重做',()=>newPaper(+id));break;
 case 'submit':{
  const m=st.mocks[id],n=papers[id].filter(k=>!m.drafts[k]?.trim()).length;
  ask('交卷并核对答案', (n?'还有 '+n+' 题未作答。':'六道题均已作答。')+'交卷后将停止计时，锁定本次答案并显示参考答案。','确认交卷',()=>{m.end=Date.now();save();render()});break}
 }
});
root.addEventListener('input',e=>{
 const el=e.target,qid=el.dataset.draft,sid=el.dataset.score;
 if(qid){
 const mock=el.dataset.exam==='yes';
 if(mock&&st.mocks[param]?.end){render(true);toast('这套卷已在其他页面交卷');return}
 const obj=mock?st.mocks[param].drafts:st.drafts;
 obj[qid]=el.value;save();el.parentNode.querySelector('.counter b').textContent=el.value.replace(/\s/g,'').length;
 if(mock){
 const n=papers[param].filter(id=>obj[id]?.trim()).length;
 $('#score').textContent='已作答 '+n+' / 6 题';
 $$('.jumpnos button').forEach((b,i)=>b.classList.toggle('answered',!!obj[papers[param][i]]?.trim()));
 }
 }else if(sid){
 const m=st.mocks[param];
 if(el.value==='')delete m.scores[sid];
 else {const v=Math.min(+el.max,Math.max(0,Math.floor(+el.value)));m.scores[sid]=v;if(+el.value!==v)el.value=v}
 save();updateScores(param);
 $$('.jumpnos button')[papers[param].indexOf(sid)].classList.toggle('answered',m.scores[sid]!=null);
 }
});
root.addEventListener('change',e=>{
 const el=e.target;
 if(el.id==='topicFilter')go('practice/'+el.dataset.kind+'/'+el.value);
 if('rush' in el.dataset)toggle(st.rush,+el.dataset.rush);
});
window.addEventListener('afterprint',()=>$$('[data-forprint]').forEach(el=>{el.open=false;delete el.dataset.forprint}));
if('scrollRestoration'in history)history.scrollRestoration='manual';
window.addEventListener('hashchange',()=>render());
render();
})();
