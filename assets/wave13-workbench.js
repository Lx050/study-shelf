/* Five original, self-contained teaching models. Only bounded model state is retained in this tab. */
(() => {
  'use strict';
  const slug = document.body.dataset.course;
  const $ = s => document.querySelector(s);
  const make = (tag, text) => {
    const el = document.createElement(tag);
    if (text !== undefined) el.textContent = text;
    return el;
  };
  const axis = (id, label, labels) => ({id, label, labels});
  const colors = {ink:'#244b40', line:'#527265', green:'#c8e5d7', paper:'#fbfcf8', amber:'#f4d3a5', cloudy:'#e7ede8'};
  const pageTrace = [1, 2, 3, 1, 4, 1, 2, 5];
  const segment = [0x1000, 0x1001, 0x1234, 0x1235, 0x2000];
  const offset = [0x0000, 0x0002, 0x0010, 0x0120];
  const hex = (n, digits) => n.toString(16).toUpperCase().padStart(digits, '0');
  const widthList = [120, 160, 200], paddingList = [8, 12, 20], borderList = [2, 4];
  const bitWeight = [128, 64, 32, 16, 8, 4, 2, 1];
  const papers = [
    {name:'印刷页识别',unit:'页',sample:'一组排版页',metric:'整页识别正确',setting:'字形校正',score:[12,18]},
    {name:'图片压缩',unit:'张',sample:'一组测试图',metric:'达到预设画质门槛',setting:'颜色预处理',score:[13,19]},
    {name:'离线页面',unit:'个',sample:'一组离线任务',metric:'离线测试通过',setting:'资源预缓存',score:[14,20]}
  ];
  // Numeric trials always have one correct choice, including the endpoints 0 and 255.
  function numericChoices(trueLabel, alt1, alt2, correct) {
    const choices = [alt1, alt2]; choices.splice(correct, 0, trueLabel); return choices;
  }
  function simulatePages(alg, limit) {
    const frames=[null,null,null], stamp=[-1,-1,-1], steps=[];
    for(let i=0;i<=limit;i++){
      const page=pageTrace[i], before=frames.slice(), hit=frames.indexOf(page);
      let pos=hit, evicted=null;
      if(hit<0){
        pos=frames.indexOf(null);
        if(pos<0){pos=stamp.indexOf(Math.min(...stamp));evicted=frames[pos];}
        frames[pos]=page;stamp[pos]=i;
      }else if(alg===1){stamp[pos]=i;}
      steps.push({before,after:frames.slice(),pos,page,evicted,kind:hit>=0?1:evicted===null?0:2});
    }
    return steps;
  }
  const showFrames = f => f.map(x=>x===null?'空':String(x)).join(' / ');
  const models = {
    'advanced-operating-systems':{
      cases:['首次装入','再次访问','第一次换页'], defaults:[[0,0],[0,3],[0,4]],
      axes:[axis('policy','置换算法',['FIFO · 先装入先淘汰','LRU · 最久未访问先淘汰']),axis('step','观察哪一次访问',pageTrace.map((p,i)=>'第 '+(i+1)+' 次 · 页 '+p))],
      ask:'只判断选中的这一次访问：它需要换出已有页面吗？',
      result(c,[alg,step]){
        const run=simulatePages(alg,step), r=run[step], faults=run.filter(a=>a.kind!==1).length;
        const policy=alg===0?'FIFO':'LRU', choices=['缺页，装入空框','命中，无需装入','缺页，淘汰旧页'];
        const cause=r.kind===0?'有空框，直接装入页 '+r.page+'。':r.kind===1?'页 '+r.page+' 已在页框中，不发生缺页。':'页框已满。'+policy+' 选中页 '+r.evicted+'，换入页 '+r.page+'。';
        return {choices, correct:r.kind, rows:[
          ['引用串（3 个初始空框）',pageTrace.join(' → ')],['访问前 → 访问后',showFrames(r.before)+' → '+showFrames(r.after)],
          ['第 '+(step+1)+' 次：页 '+r.page,choices[r.kind]+(r.kind===2?'；换出页 '+r.evicted:'')],
          ['截至此步','缺页 '+faults+' 次，命中 '+(run.length-faults)+' 次']
        ],note:'引用串固定，切换算法不会改变请求。命中不会刷新 FIFO 的装入次序，却会刷新 LRU 的最近访问次序。',explain:cause,
        hint:'先在“访问前”的三个页框里寻找页 '+r.page+'；不在框中才检查是否有空框。',
        draw(g){g.text(175,22,'引用串 · 高亮当前请求');pageTrace.forEach((p,i)=>{const x=16+i*40;g.box(x,34,36,28,i===step?colors.amber:i<step?colors.green:colors.paper);g.text(x+18,53,p,15)});g.text(57,92,'固定页框',13);g.text(57,124,'访问前',13);g.text(57,163,'访问后',13);
          [0,1,2].forEach((j)=>{const x=99+j*74;g.text(x+31,92,'框 '+(j+1),13);g.box(x,101,62,30,colors.paper);g.text(x+31,121,r.before[j]??'空');g.box(x,140,62,30,j===r.pos?colors.green:colors.paper);g.text(x+31,160,r.after[j]??'空')});}
        };
      }
    },
    'computer-basics':{
      cases:['只有最低位','交替的位','最高位也为 1'], defaults:[[1],[85],[128]], axes:[],
      bits:true, ask:'把当前 8 位看作无符号数：它的十进制值是多少？',
      result(c,[v]){
        const bits=v.toString(2).padStart(8,'0'), sum=bitWeight.filter((_,j)=>bits[j]==='1'), correct=(c+Math.abs(v-this.defaults[c][0]))%3;
        const choices=numericChoices(String(v),String(v<=253?v+1:v-1),String(v<=253?v+2:v-2),correct);
        const expression=sum.length?sum.join(' + '):'所有位均为 0';
        return {choices,correct,rows:[['二进制（高位在左）',bits],['只加值为 1 的位权',expression],['十进制结果',v+'（范围 0 至 255）']],note:'点按某一位，只有该位翻转。最右位的权值为 1，向左每移一位，权值乘 2。最高位在此不是符号位。',explain:'二进制 '+bits+' 中，'+expression+'，所以十进制值是 '+v+'。',hint:'把每个 1 对应的位权圈出来，0 对应的列不计入总和。',
        draw(g){g.text(175,27,'一个字节 · 自左向右读');bits.split('').forEach((bit,j)=>{const x=8+42*j;g.text(x+19,62,'b'+(7-j),12);g.box(x,72,39,43,bit==='1'?colors.green:colors.cloudy);g.text(x+19,100,bit,22);g.text(x+19,140,bitWeight[j],14)});g.text(175,174,'下排是位权，不是位号',13);}
        };
      }
    },
    'graduation-thesis':{
      cases:papers.map(e=>e.name),defaults:[[0],[1],[2]],axes:[axis('design','比较设计',['只测一组','使用不同样本的两组','同一样本配对控制实验'])],
      ask:'只看当前证据，下面哪一种结论最强、又不越界？',
      result(c,[design]){
        const p=papers[c], [a,b]=p.score, metric=p.metric, unit=p.unit;
        const methods=[
          '只开启“'+p.setting+'”，在'+p.sample+'上测了一次。没有关闭该设置的对照组。',
          '甲批关闭、乙批开启“'+p.setting+'”。各用 24 '+unit+'不同样本，难度未匹配。',
          '让同一批 24 '+unit+'分别在开、关“'+p.setting+'”下各测一次。逐例配对，随机交替测试顺序，每次重置环境，其他条件固定。'
        ];
        const readings=design===0?'开启：'+b+'/24 '+unit+metric:'关闭：'+a+'/24；开启：'+b+'/24';
        const claims=['只报告这一组的结果','报告组间差异，不归因','限定测试条件，支持因果解释'];
        const limits=['没有对照，不能说开关改善了结果。','两批样本不同，差异也可能来自样本难度。','在这些受控测试输入上，此设置让通过总数净增 '+(b-a)+'；不能说每个样本都受益，也不能推及所有输入。'];
        return {choices:claims,correct:design,rows:[['研究对象（原创模拟数据）',p.name+'；指标：'+metric],['怎样取证',methods[design]],['观察结果',readings],['结论边界',limits[design]]],note:'不按数值大小判因果。问两件事：有没有对照？两组之间是否只有待研究的设置不同？',
        explain:limits[design],hint:design===0?'先找有没有另一个条件的观察记录。':design===1?'注意甲、乙两批并非同一组输入。':'先检查同一批输入、重置环境、只改变一个条件这三条约束。',
        draw(g){g.text(175,27,['单组测量','不同样本，分组观察','同样本，配对复测'][design]);const chart=(left,val,label,col)=>{g.box(left,48,59,96,colors.cloudy);g.box(left,144-val*4,59,val*4,col);g.text(left+29.5,137,val+'/24',14);g.text(left+29.5,164,label,13)};if(design===0)chart(145,b,'开启',colors.green);else{chart(84,a,'关闭',colors.amber);chart(208,b,'开启',colors.green)};}
        };
      }
    },
    'microcomputer-interface':{
      cases:['原地址 1234:0010','别名 1235:0000','离段首两个字节'],defaults:[[2,2],[3,0],[4,1]],
      axes:[axis('segment','段值（十六进制）',segment.map(x=>hex(x,4))),axis('offset','偏移（十六进制）',offset.map(x=>hex(x,4)))],
      ask:'按 8086 实模式的寻址规则，应访问哪个物理字节地址？',
      result(c,[s,o]){
        const seg=segment[s],off=offset[o],base=seg*16,paddr=base+off,address=hex(paddr,5)+'H';
        const correct=(c+Math.abs(s-this.defaults[c][0])+Math.abs(o-this.defaults[c][1]))%3;
        const choices=numericChoices(address,hex(seg+off,5)+'H',hex(base+off+16,5)+'H',correct);
        const boundaries='这里只提供不超过 FFFFFH 的组合，不涉及 20 位地址回绕。段值左移一位十六进制数位（即 4 个二进制位），偏移以字节为单位。';
        return {choices,correct,rows:[['逻辑地址（段:偏移）',hex(seg,4)+':'+hex(off,4)],['先求段基址',hex(seg,4)+'H × 10H = '+hex(base,5)+'H'],['再加偏移',hex(base,5)+'H + '+hex(off,4)+'H = '+address],['核对别名','1234:0010 和 1235:0000 均指向 12350H']],note:boundaries,explain:'段基址 '+hex(base,5)+'H 加上 '+hex(off,4)+'H，得到 '+address+'。',hint:'乘的是十进制 16，也就是十六进制 10H；先移位，不要把段值直接和偏移相加。',
        draw(g){g.text(175,25,'两步形成物理地址');g.box(12,46,131,42,colors.paper);g.text(77,72,'段 '+hex(seg,4)+'H');g.text(174,73,'× 10H',13);g.box(210,46,128,42,colors.amber);g.text(274,72,hex(base,5)+'H');g.text(174,120,'加偏移 '+hex(off,4)+'H',15);g.box(100,133,150,39,colors.green);g.text(175,158,address,20);}
        };
      }
    },
    'web-development':{
      cases:['内容宽 120','边框宽 160','双侧厚边框'],defaults:[[0,0,0,0],[1,1,1,0],[0,2,2,1]],
      axes:[axis('box-sizing','box-sizing',['content-box','border-box']),axis('width','声明 width（px）',widthList),axis('padding','每侧 padding（px）',paddingList),axis('border','每侧 border（px）',borderList)],
      ask:'不计 margin，盒子从左外边框到右外边框一共多宽？',
      result(c,[mode,wi,pi,bi]){
        const w=widthList[wi], p=paddingList[pi], b=borderList[bi], extra=2*(p+b), content=mode===0?w:w-extra, outer=content+extra;
        const correct=(c+[mode,wi,pi,bi].reduce((n,v,j)=>n+Math.abs(v-this.defaults[c][j]),0))%3;
        const choices=numericChoices(outer+' px',(mode===0?w:content)+' px',(content+p+b)+' px',correct);
        return {choices,correct,rows:[['CSS 声明',(mode?'border-box':'content-box')+'；width: '+w+'px'],['左右共占','2 × ('+p+' + '+b+') = '+extra+' px'],['内容区宽',content+' px'],['含边框总宽',outer+' px']],
        note:'固定单行水平方向，左右 padding 和 border 对称。这里不计 margin，也没有滚动条、最小宽度或布局挤压。',explain:mode?'border-box 已把两侧内边距和边框计入声明宽度，总宽仍是 '+w+' px。':'content-box 的 width 只给内容区，所以总宽为 '+w+' + '+extra+' = '+outer+' px。',
        hint:mode?'声明宽度已经量到外边框，不要重复相加。':'左右各有一份 padding 和 border，不能只加一侧。',
        draw(g){const scale=Math.min(1.2,290/outer),x=(350-outer*scale)/2;g.text(175,24,'横截面 · '+(mode?'border-box':'content-box'));g.box(x,49,outer*scale,78,colors.ink,0);g.box(x+b*scale,53,(outer-2*b)*scale,70,colors.amber,0);g.box(x+(b+p)*scale,60,content*scale,56,colors.green,0);g.text(175,93,'内容 '+content+' px',14);g.rule(x,145,x+outer*scale,145);g.rule(x,139,x,152);g.rule(x+outer*scale,139,x+outer*scale,152);g.text(175,173,'外边框到外边框：'+outer+' px',14);}
        };
      }
    }
  };
  const m=models[slug]; if(!m)return;
  const ctr=$('#controls'),svg=$('#lab-plot'),reading=$('#lab-readings'),feedback=$('#lab-answer');
  const knob=make('div');knob.className='lab-knobs';ctr.after(knob);
  const button=(txt,onClick)=>{const el=make('button',txt);el.type='button';el.addEventListener('click',onClick);return el;};
  let stage=0,values=m.defaults[0].slice(),picked=-1;
  function reset(i){stage=i;values=m.defaults[i].slice();picked=-1;render();}
  const presets=m.cases.map((text,i)=>{const b=button(text,()=>reset(i));b.dataset.case=i;ctr.append(b);return b;});
  const selects=m.axes.map(({id,label,labels},j)=>{
    const wrap=make('label'),sel=make('select');sel.id='lab-'+id;sel.setAttribute('aria-label',label);
    labels.forEach((text,i)=>{const op=make('option',String(text));op.value=String(i);sel.append(op);});
    sel.addEventListener('change',()=>{values[j]=sel.selectedIndex;picked=-1;render();});
    wrap.append(make('span',label),sel);knob.append(wrap);return sel;
  });
  const toggles=[];
  if(m.bits){
    const group=make('div');group.setAttribute('role','group');group.setAttribute('aria-label','翻转八个位');group.style.cssText='display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:6px;width:min(100%,440px)';
    const label=make('span','点按翻转该位（b7 是最高位，b0 是最低位）');label.style.gridColumn='1/-1';group.append(label);knob.append(group);
    bitWeight.forEach((weight,i)=>{const b=button('',()=>{values[0]^=weight;picked=-1;render();});b.dataset.bit=7-i;b.style.cssText='font:inherit;min-height:44px;color:#244b40;border:1px solid #729381;border-radius:8px;cursor:pointer';group.append(b);toggles.push(b);});
  }
  const field=make('fieldset');field.append(make('legend',m.ask));$('.scene').before(field);
  const answers=[0,1,2].map(i=>{const b=button('',()=>{picked=i;render();});b.dataset.answer=i;field.append(b);return b;});
  const addShape=(tag,attr,content)=>{const n=document.createElementNS('http://www.w3.org/2000/svg',tag);Object.entries(attr).forEach(([k,v])=>n.setAttribute(k,v));if(content!==undefined)n.textContent=content;svg.append(n);};
  const g={
    text(x,y,t,size=16){addShape('text',{x,y,'text-anchor':'middle','font-size':size,fill:colors.ink},t);},
    box(x,y,w,h,fill,r=4){addShape('rect',{x,y,width:w,height:h,rx:r,fill,stroke:r?colors.line:'none','stroke-width':1});},
    rule(x1,y1,x2,y2){addShape('line',{x1,y1,x2,y2,stroke:colors.line,'stroke-width':2});}
  };
  function render(){
    const result=m.result(stage,values);
    presets.forEach((b,i)=>b.setAttribute('aria-pressed',String(i===stage)));
    selects.forEach((s,j)=>s.selectedIndex=values[j]);
    toggles.forEach((b,j)=>{const on=(values[0]&bitWeight[j])!==0;const bit='b'+(7-j);b.textContent=bit+' = '+Number(on);b.setAttribute('aria-label',bit+'，位权 '+bitWeight[j]+'，当前 '+Number(on));b.setAttribute('aria-pressed',String(on));b.style.background=on?colors.green:colors.paper;});
    answers.forEach((b,i)=>{b.textContent=result.choices[i];b.setAttribute('aria-pressed',String(i===picked));});
    reading.replaceChildren(...result.rows.map(([label,v])=>{const item=make('div');item.append(make('dt',label),make('dd',v));return item;}));
    $('#lab-note').textContent=result.note;svg.replaceChildren();result.draw(g);svg.setAttribute('aria-label',result.rows.map(r=>r.join('：')).join('；'));
    feedback.textContent=picked===-1?'先做判断；可随时改变条件再试。':picked===result.correct?'判断正确。'+result.explain:'再想一步：'+result.hint;
  }
  render();
  window.LabWorkspace.mount(
    ()=>({stage,values:values.slice(),picked}),
    d=>{
      const inRange=(v,max)=>Number.isInteger(v)&&v>=0&&v<=max;
      if(!d||!inRange(d.stage,2)||!Number.isInteger(d.picked)||d.picked< -1||d.picked>2||!Array.isArray(d.values))return;
      const limits=m.bits?[255]:m.axes.map(a=>a.labels.length-1);
      if(d.values.length!==limits.length||!d.values.every((n,j)=>inRange(n,limits[j])))return;
      stage=d.stage;values=d.values.slice();picked=d.picked;render();
    }
  );
})();
