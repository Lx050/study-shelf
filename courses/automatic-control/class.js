/* Interactive examples for the six-chapter control course. All models are evaluated locally. */
(() => {
  'use strict';
  const $=(q,p=document)=>p.querySelector(q);
  const $$=(q,p=document)=>Array.from(p.querySelectorAll(q));
  const input=$('#hwfind');
  const norm=x=>x.normalize('NFKC').toLowerCase().replace(/[\s第题]/g,'').replace(/[—－.]/g,'-').replace(/波德|bode/g,'伯德').replace(/routh/g,'劳斯').replace(/梅逊/g,'梅森');
  function filter(){
    let found=0;
    const query=norm(input.value);
    $$('[data-group]').forEach(group=>{
      let n=0;
      $$('.row',group).forEach(el=>{
        const target=$(el.hash);
        const haystack=norm(el.textContent+' '+$('.task p',target).textContent+' '+$('.hint',target).textContent);
        el.hidden=!haystack.includes(query);
        if (!el.hidden) n++;
      });
      group.hidden=n===0;
      found+=n;
    });
    $('#hwstatus').textContent=found?'共 '+found+' 组　·　先试做，再展开推导':'没找到这项，试试只输题号，如 4-3。';
  }
  input.addEventListener('input',filter);
  filter();

  const {PI,abs,sqrt,log10,atan,atan2,cos,sin,exp,min,max,hypot}=Math;
  const deg=180/PI,green='#0c755c',blue='#536ead',ink='#bdd0c8',orange='#bd540f';
  const f=(v,d=4)=>Number(v.toFixed(d));
  const range=(n,fn)=>Array.from({length:n},(_,i)=>fn(i));
  const dot=(x,y,c=orange,r=4)=>`<circle cx="${x}" cy="${y}" r="${r}" fill="${c}" stroke="white" stroke-width="1.2"/>`;
  const text=(x,y,s,a='middle',fs=14)=>`<text x="${x}" y="${y}" text-anchor="${a}" font-size="${fs}">${s}</text>`;
  const line=(x,y,a,b,c=ink,style='')=>`<line x1="${x}" y1="${y}" x2="${a}" y2="${b}" stroke="${c}" stroke-dasharray="${style}" stroke-width="1.25"/>`;
  const path=(pts,c=green,style='',width=2.2)=>`<polyline points="${pts.map(([x,y])=>f(x,2)+','+f(y,2)).join(' ')}" stroke="${c}" fill="none" stroke-width="${width}" stroke-linejoin="round" stroke-dasharray="${style}"/>`;
  const svg=(h,body,desc)=>`<svg class="work-plot" viewBox="0 0 440 ${h}" role="img" aria-label="${desc}">${body}</svg>`;
  const result=s=>`<div class="result">${s}</div>`;
  const para=s=>`<p class="probe">${s}</p>`;
  const legends=(...items)=>`<div class="graphkey">${items.map(s=>'<span>'+s+'</span>').join('')}</div>`;
  function controls(el,items,label,def,init){
    const index=Number(el.dataset.preset??def);
    el.innerHTML=`<label class="choice">${label}<select>${items.map((item,i)=>`<option value="${i}">${item[0]}</option>`).join('')}</select></label><div class="case"></div><div class="tune"></div><div class="readout" aria-live="polite"></div>`;
    const select=$('select',el);select.value=index;
    function update(){
      const model=items[+select.value];
      $('.case',el).textContent=model[1];
      init(model,$('.tune',el),$('.readout',el),+select.value);
    }
    select.onchange=update;update();
  }
  function slider(root,label,left,right,val,step,presets,run){
    root.innerHTML=`<label>${label}<input type="range" min="${left}" max="${right}" step="${step}" value="${val}"></label>`+presets.map(([name],i)=>`<button type="button" data-set="${i}">${name}</button>`).join('');
    const ctrl=$('input',root);
    const buttons=$$('button',root);
    function render(v){
      buttons.forEach((b,i)=>b.setAttribute('aria-pressed',Math.abs(v-presets[i][1])<1e-8));
      run(v);
    }
    ctrl.oninput=()=>render(+ctrl.value);
    buttons.forEach((b,i)=>b.onclick=()=>{ctrl.value=presets[i][1];render(presets[i][1]);});render(val);
  }

  function time(el){
    const models=[[.5,2],[.1,5],[.1,10],[.1,1],[.5,5]];
    controls(el,models.map(([z,w],i)=>[(i?'3-8 · 组 '+i:'3-5')+'　ζ='+z+'，ωₙ='+w,'Φ(s) = '+w*w+' / (s² + '+f(2*z*w)+'s + '+w*w+')',z,w]),'选择课堂参数',1,([,,z,w],t,out)=>{
      const wd=w*sqrt(1-z*z),peak=PI/wd,os=exp(-z*w*peak),bound=-Math.log(.05*sqrt(1-z*z))/(z*w);
      const end=max(1.22*bound,peak*1.6);
      const y=x=>1-exp(-z*w*x)*(cos(wd*x)+z*w/wd*sin(wd*x));
      const X=x=>47+374*x/end,Y=v=>233-107*v;
      let g=`<rect x="47" y="${Y(1.05)}" width="374" height="10.7" fill="#c9e5d6"/>`+line(47,14,47,233)+line(47,233,420,233);
      for(let n of [0,.5,1,1.5,2])g+=line(47,Y(n),420,Y(n))+text(39,Y(n)+5,n,'end');
      for(let n=0;n<=4;n++) g+=text(X(end*n/4),253,f(end*n/4,2),n===4?'end':'middle');
      g+=text(238,277,'时间 t / s')+line(X(bound),18,X(bound),233,blue,'4 4')+path(range(661,i=>[X(end*i/660),Y(y(end*i/660))]));
      slider(t,'沿时间轴查看输出',0,end,peak,end/1000,[['首峰',peak],['简式时间',3/(z*w)],['包络上界',bound]],v=>{
        out.innerHTML=result(`t = ${f(v)} s　·　c(t) ≈ ${f(y(v))}`)+legends('阶跃响应','5% 包络上界','当前时刻')+svg(290,g+dot(X(v),Y(y(v)))+line(X(v),Y(y(v)),X(v),233,orange,'3 4'),'阶跃响应与终值误差带')+para(`峰值时间 ${f(peak)} s，超调 ${f(100*os,2)}%。浅绿色区域是 0.95 至 1.05。简式 3/(ζωₙ) 得 ${f(3/(z*w))} s，包络上界为 ${f(bound)} s。`);
      });
    });
  }

  // Coefficients are highest power first. The gain is exactly the one shown to the student.
  const rootModels=[
    ['4-2 · 二重极点','K₀ / [s²(s+1)]',[1,1,0,0],[1],5,[['观察',1]]],
    ['4-3(1) · 复极点','K₀ / [s(s²+2s+5)]',[1,2,5,0],[1],24,[['稳定',4],['临界',10]]],
    ['4-3(3) · 四阶','K₀ / [s(s+1)(s+2)(s+5)]',[1,8,17,10,0],[1],60,[['左段分离',24.05727870023589],['临界',19.6875]]],
    ['4-4 · 加零点','K₀(s+0.5) / [s²(s+1)]',[1,1,0,0],[1,.5],4,[['观察',1]]],
    ['4-5 · 等阻尼','K₀ / [s(s+1)(s+2)(s+3)]',[1,6,11,6,0],[1],24,[['分离',1],['ζ=0.5',2.406271531925803],['临界',10]]],
    ['4-6 · 稳定区间','(s+1)²(4s/7−1) + K(2s+1) = 0',[4,1,-10,-7],[14,7],3,[['下界',1],['稳定',1.15],['上界',9/7]]],
    ['4-7 · 两个实根区间','K(1+0.25s) / [s(1+0.5s)]',[1,2,0],[.5,2],28,[['分离',12-8*sqrt(2)],['会合',12+8*sqrt(2)],['反例',24]]],
    ['4-10(1) · 会合点','K₀(s+2) / (s²+2s+5)',[1,2,5],[1,2],10,[['会合',2+2*sqrt(5)]]],
    ['4-11 · 振荡环节','K / [s(s²+2s+2)]',[1,2,2,0],[1],14,[['稳定',2],['临界',4]]],
    ['4-12 · 等阻尼','K(s+2) / [s(s+1)(s+3)]',[1,4,3,0],[1,2],15,[['ζ=0.5',2.4444123221145895],['比较',6.45]]],
    ['A38 · 三个实极点','K / [s(s+1)(s+3)]',[1,4,3,0],[1],25,[['分离',.63113030944],['临界',12]]],
    ['4-4 · a=0.05','K₀(s+0.05) / [s²(s+1)]',[1,1,0,0],[1,.05],.5,[['三实根',.23],['一实两复',.4]]],
    ['4-4 · a=1/9','K₀(s+1/9) / [s²(s+1)]',[1,1,0,0],[1,1/9],.6,[['三重根',1/3],['观察',.5]]]
  ];
  function polynomial(d,n,gain){
    return d.map((v,j)=>(v+gain*(n[j-d.length+n.length]||0))/d[0]);
  }
  // Durand–Kerner on a scaled circle, with an exact quadratic branch for double roots.
  function roots(a){
    let n=a.length-1;
    if(n===2){
      const mid=-a[1]/2,disc=mid*mid-a[2],v=sqrt(abs(disc));
      return disc>=0?[[mid-v,0],[mid+v,0]]:[[mid,v],[mid,-v]];
    }
    const r=2*max(1,...a.slice(1).map((v,i)=>Math.pow(abs(v),1/(i+1))));
    let p=range(n,i=>[r*cos(2*PI*(i+.17)/n),r*sin(2*PI*(i+.17)/n)]);
    for(let m=0;m<105;m++){
      let delta=0;
      for(let i=0;i<n;i++){
        const [x,y]=p[i];
        let u=1,v=0,s=1,t=0;
        for(let j=1;j<=n;j++) [u,v]=[u*x-v*y+a[j],u*y+v*x];
        for(let j=0;j<n;j++) if(j!==i){
          const b=x-p[j][0],c=y-p[j][1];[s,t]=[s*b-t*c,s*c+t*b];
        }
        const denom=s*s+t*t;
        if(denom<1e-30)continue;
        const dx=(u*s+v*t)/denom,dy=(v*s-u*t)/denom;
        p[i]=[x-dx,y-dy];delta=max(delta,abs(dx)+abs(dy));
      }
      if(delta<1e-11)break;
    }
    return p.map(z=>z.map(v=>abs(v)<1e-7?0:v));
  }
  function rootsLab(el){
    controls(el,rootModels,'选择作业模型',2,([name,formula,d,n,end,presets],t,out,idx)=>{
      const at=k=>idx===12 && abs(k-1/3)<1e-12 ? range(3,()=>[-1/3,0]) : roots(polynomial(d,n,k));
      const keys=[0,...range(240,i=>end*((i+1)/240)**2),...presets.map(a=>a[1])].sort((a,b)=>a-b);
      const tracks=at(0).map(point=>[point]);
      for(const k of keys.slice(1)){
        const points=at(k);
        for(const tr of tracks){
          const [x,y]=tr.at(-1);
          const dist=([u,v])=>(u-x)**2+(v-y)**2;
          points.sort((a,b)=>dist(a)-dist(b));
          tr.push(points.shift());
        }
      }
      const endpt=n.length>1?[-n[1]/n[0]]:[];
      const xx=tracks.flat().map(z=>z[0]).concat(endpt);
      const mid=(min(...xx)+max(...xx))/2;
      const scale=min(340/max(1,max(...xx)-min(...xx)),123/max(.6,...tracks.flat().map(z=>abs(z[1]))));
      const X=x=>223+scale*(x-mid),Y=y=>157-scale*y;
      const every=scale>85?.5:scale>43?1:2;
      let g=line(12,157,427,157)+line(X(0),12,X(0),295)+text(421,143,'实轴','end')+text(X(0)-8,21,'虚轴','end');
      for(let x=-20;x<15;x+=every)if(X(x)>18&&X(x)<424)g+=line(X(x),154,X(x),160,green)+text(X(x),178,x);
      for(let y=every;scale*y<117;y+=every)for(let s of [-1,1])g+=text(X(0)-7,Y(y*s)+4,s*y+'j','end',13);
      if([4,9].includes(idx)){
        const v=min(130/sqrt(3),X(0)-12);
        for(const s of [-1,1])g+=line(X(0),157,X(0)-v,157+s*sqrt(3)*v,blue,'4 4');
      }
      for(const tr of tracks){
        g+=path(tr.map(([x,y])=>[X(x),Y(y)]));
        g+=text(X(tr[0][0]),Y(tr[0][1])+6,'×','middle',23);
      }
      for(const z of endpt)g+=`<circle cx="${X(z)}" cy="157" r="6" stroke="${blue}" stroke-width="2" fill="white"/>`;
      const varName=formula.includes('K₀')?'K₀':'K';
      slider(t,'调节增益 '+varName,0,end,presets[0][1],.0001,[['起点',0],...presets,['末端',end]],k=>{
        const p=at(k),right=p.filter(z=>z[0]>1e-6).length,border=p.some(z=>abs(z[0])<1e-6);
        const status=right?right+' 个右半面根':border?'有虚轴根':'全部在左半面';
        const vals=p.sort((a,b)=>a[0]-b[0]||a[1]-b[1]).map(([x,y])=>f(x,5)+(abs(y)>1e-5?(y>0?'+':'−')+f(abs(y),5)+'j':''));
        out.innerHTML=result(`${varName} = ${f(k,6)}　·　${status}`)+svg(312,g+p.map(([x,y])=>dot(X(x),Y(y))).join(''),'随增益变化的闭环根，横轴实部，纵轴虚部')+
        para('当前特征根　'+vals.join('，'))+para(`× 为起点，○ 为有限零点。绿线画出 0 至 ${end} 的轨迹，橙色是当前位置。重根会重叠。${[4,9].includes(idx)?'蓝色射线的阻尼比为 0.5。':''}`);
      });
    });
  }


  // Each tuple contains DC coefficient, integral order, first-order pole/zero time
  // constants, second-order factor, optional right-half-plane pole and phase crossing.
  const models=[
    ['5-5(1) · 两个惯性环节','1 / [(1+s)(1+2s)]',1,0,[1,2],[]],
    ['5-5(3) · 双积分','1 / [s²(1+s)(1+2s)]',1,2,[1,2],[]],
    ['5-6(2) · 振荡环节','100 / [s(s²+s+1)(6s+1)]',100,1,[6],[],true,false,1/sqrt(7)],
    ['5-6(4) · 两极一零','(1+0.2s) / [s(1+2s)(1+10s)]',1,1,[2,10],[.2],false,false,1/sqrt(17.6)],
    ['5-10 · 两种裕度','250 / [s(s+5)(s+15)]',250/75,1,[.2,1/15],[],false,false,sqrt(75)],
    ['5-11(1) · 小裕度','10 / [s(1+0.5s)(1+0.1s)]',10,1,[.5,.1],[],false,false,sqrt(20)],
    ['5-12(1) · 奈氏判据','1 / [s(s+1)(2s+1)]',1,1,[1,2],[],false,false,1/sqrt(2)],
    ['5-12(3) · 右半面极点','1 / [s(s−1)]，取 K=T=1',1,1,[],[],false,true],
    ['5-15 · 已知增益裕度','0.1 / [s(s²+s+1)]',.1,1,[],[],true,false,1],
    ['5-21 · 斜坡误差','2(5s+1) / [s(10s+1)(0.25s+1)]',2,1,[10,.25],[5]],
    ['6-1、6-2 · 校正前','2500 / [s(s+25)]',100,1,[.04],[]],
    ['6-1 · 超前后','2500(1+0.02557s) / [s(s+25)(1+0.01162s)]',100,1,[.04,.01162],[.02557]],
    ['6-2 · 滞后后','2500(1+0.4762s) / [s(s+25)(1+1.7363s)]',100,1,[.04,1.7363],[.4762]],
    ['A39 · 按图取双极点','100(1+0.5s) / [s(1+5s)(1+0.01s)²]',100,1,[5,.01,.01],[.5]],
    ['A39 · 按书末列式','100(1+0.5s) / [s(1+5s)(1+0.01s)]',100,1,[5,.01],[.5]],
    ['B47 · 最小相位','50(1+s) / [s(1+10s)(1+0.05s)]',50,1,[10,.05],[1]]
  ];
  function freqLab(el){
    controls(el,models,'选择频域模型',5,([name,formula,k,n,p,z,second,rhp,wg],t,out,idx)=>{
      const mag=(w,linear=false)=>{
        const g=a=>linear?max(1,a):hypot(1,a);
        let value=k/w**n;
        for(const c of p)value/=g(w*c);
        for(const c of z)value*=g(w*c);
        if(second)value/=linear?max(1,w*w):hypot(1-w*w,w);
        if(rhp)value/=g(w);
        return value;
      };
      const phase=w=>-90*n+deg*(z.reduce((a,c)=>a+atan(w*c),0)-p.reduce((a,c)=>a+atan(w*c),0)-(second?atan2(w,1-w*w):0)-(rhp?PI-atan(w):0));
      let lo=1e-5,hi=1e5;
      for(let j=0;j<80;j++){
        const w=sqrt(lo*hi);
        if(mag(w)>1)lo=w;else hi=w;
      }
      const wc=n?sqrt(lo*hi):null;
      const low=idx>=13?-2:idx>=10?0:-2,high=idx>=13?3:idx>=10?4:2;
      const W=i=>10**(low+i*(high-low));
      const X=w=>52+364*(log10(w)-low)/(high-low);
      const db=w=>20*log10(mag(w));
      const top=20*Math.ceil(max(20,db(W(0)))/20);
      const bottom=20*Math.floor(min(-20,db(W(1)))/20);
      const Y=d=>20+138*(top-d)/(top-bottom),Z=angle=>207-angle*.38;
      const axisX=v=>238+60*v,axisY=v=>509-60*v;
      let g='';
      for(let v=low;v<=high;v++){
        const x=X(10**v);
        g+=line(x,19,x,164)+line(x,201,x,350)+text(x,365,10**v);
      }
      for(const d of new Set([top,0,bottom])){
        g+=line(52,Y(d),416,Y(d),d?ink:'#8c9e92')+text(44,Y(d)+5,d,'end');
      }
      for(const a of [0,-90,-180,-270,-360]){
        g+=line(52,Z(a),416,Z(a),a===-180?'#c39f7c':ink)+text(44,Z(a)+4,a+'°','end');
      }
      g+=text(55,12,'幅值 / dB','start',13)+text(55,190,'相位 / °','start',13)+text(235,388,'角频率 / (rad/s) · 对数刻度');
      g+=path(range(351,i=>[X(W(i/350)),Y(20*log10(mag(W(i/350),true)))]),blue,'6 4',1.7);
      g+=path(range(351,i=>[X(W(i/350)),Y(db(W(i/350)))]))+path(range(351,i=>[X(W(i/350)),Z(phase(W(i/350)))]));
      if(wc)g+=line(X(wc),20,X(wc),349,green,'2 5')+dot(X(wc),Y(0),green);
      const xy=w=>[mag(w)*cos(phase(w)/deg),mag(w)*sin(phase(w)/deg)];
      g+=text(16,417,'奈氏图 · 正负频率支（局部）','start')+line(25,509,421,509)+line(238,428,238,594)+text(415,501,'实部','end')+text(225,443,'虚部','end');
      for(const d of [-2,-1,0,1,2])g+=text(axisX(d),530,d);
      for(const d of [-1,1])g+=text(248,axisY(d)+5,d+'j','start');
      // A single scale along both axes makes distances from −1 visually comparable.
      const nx=axisX;
      for(const s of [1,-1]){
        const rows=range(601,i=>xy(10**(-4+i/75))).map(([x,y])=>[nx(x),axisY(s*y)]);
        let visible=[];
        for(const [x,y] of rows){
          if(x>18&&x<420&&y>425&&y<595){visible.push([x,y]);}
          else if(visible.length){g+=path(visible,s===1?green:blue,s===1?'':'4 5',1.9);visible=[];}
        }
        g+=path(visible,s===1?green:blue,s===1?'':'4 5',1.9);
      }
      g+=text(nx(-1),515,'×','middle',21);
      const buttons=[];
      if(wc)buttons.push(['0 dB 点',log10(wc)]);
      if(wg)buttons.push(['−180° 点',log10(wg)]);
      if(idx<2)buttons.push(['虚轴交点',log10(1/sqrt(2))]);
      buttons.push(['ω = 1',0]);
      slider(t,'滑动读图 · 频率按对数变化',low,high,buttons[0][1],.0001,buttons,v=>{
        const w=10**v,[x,y]=xy(w);
        let notes=wc?`ωc ≈ ${f(wc)} rad/s　·　γ ≈ ${f(180+phase(wc),2)}°`:'直流增益为 1，无正频率 0 dB 穿越';
        if(wg)notes+=`<br>ωg ≈ ${f(wg)} rad/s　·　h ≈ ${f(-db(wg),3)} dB`;
        const inside=nx(x)>18&&nx(x)<420&&axisY(y)>425&&axisY(y)<595;
        let overlay=line(X(w),18,X(w),350,orange,'3 3')+dot(X(w),Y(db(w)))+dot(X(w),Z(phase(w)));
        if(inside)overlay+=dot(nx(x),axisY(y));
        out.innerHTML=result(notes)+para(`ω = ${f(w)}，精确幅值 ${f(db(w),2)} dB，折线 ${f(20*log10(mag(w,true)),2)} dB，相位 ${f(phase(w),2)}°。`)+legends('精确曲线','渐近线 / 负频支','读数')+
          svg(607,g+overlay,'伯德图对照渐近线与当前读数，下面给出有限范围的奈氏图')+
          para(`L(jω) ≈ ${f(x)} ${y<0?'−':'+'} j${f(abs(y))}。${inside?'橙点与上图同频。':'当前点在图示范围外。'}奈氏图的蓝色虚线表示共轭支。图中省略无穷远绕行弧，计圈须另补。`)+
          (rhp?para('开环有右半面极点，需用完整判据，不能单凭相角裕度判稳。'):'');
      });
    });
  }
  const oldLab=window.examLab;
  const labs={time,roots:rootsLab,freq:freqLab};
  window.examLab=el=>(labs[el.dataset.lab]||oldLab)(el);
})();
