/* Deterministic classroom models. No requests, tracking or stored inputs. */
window.examLab = function(root){
  'use strict';
  const {PI,abs,atan,log10,log2,cos,sin,exp,sqrt,pow,floor,max,min,acos,cbrt}=Math;
  const f=(n,k=4)=>Number(n.toFixed(k)),rad=180/PI;
  const bin=(i,n)=>i.toString(2).padStart(n,'0');
  const range=(n,fn)=>Array.from({length:n},(_,i)=>fn(i));
  const green='#086e5c',orange='#b7571b',blue='#335f9a',gray='#b6cfc3';
  const svg=(h,content,label,w=500)=>`<svg viewBox="0 0 ${w} ${h}" role="img" aria-label="${label}">${content}</svg>`;
  const txt=(x,y,t,a='middle',size=15)=>`<text x="${x}" y="${y}" text-anchor="${a}" font-size="${size}">${t}</text>`;
  const ln=(x,y,u,v,c=gray,d='')=>`<line x1="${x}" y1="${y}" x2="${u}" y2="${v}" stroke="${c}" stroke-width="1.2" stroke-dasharray="${d}"/>`;
  const dot=(x,y,c=orange,r=4.5)=>`<circle cx="${x}" cy="${y}" r="${r}" fill="${c}" stroke="white" stroke-width="1"/>`;
  const path=(pts,c=green,width=2.4)=>`<polyline points="${pts.map(([x,y])=>f(x,2)+','+f(y,2)).join(' ')}" fill="none" stroke="${c}" stroke-width="${width}" stroke-linejoin="round"/>`;
  const curve=(fn,c,n=220)=>path(range(n+1,i=>fn(i/n)),c);
  const out=t=>`<div class="result">${t}</div>`;
  const p=t=>`<p class="copy">${t}</p>`;
  const table=(rows,idx=-1)=>'<div class="scroll" tabindex="0"><table>'+rows.map((row,i)=>`<tr class="${i===idx?'active':''}">${row.map((x,j)=>i&&j?`<td>${x}</td>`:`<th>${x}</th>`).join('')}</tr>`).join('')+'</table></div>';
  const box=(x,y,w,t)=>`<rect x="${x}" y="${y-17}" width="${w}" height="34" rx="5" fill="#e0eee7" stroke="#70a795"/>`+txt(x+w/2,y+5,t);
  const node=(x,y)=>`<circle cx="${x}" cy="${y}" r="12" fill="white" stroke="#21705b"/>`+txt(x,y+5,'Σ');
  const arrow=(x,y,u,v)=>ln(x,y,u,v,green)+`<path d="M-8 -4 L0 0 L-8 4" transform="translate(${u} ${v}) rotate(${Math.atan2(v-y,u-x)*rad})" fill="none" stroke="${green}" stroke-width="2"/>`;
  function form(fields,presets,run) {
    root.innerHTML='<div class="controls">'+fields.map(([name,val,lo,hi,step])=>{
      const el=Array.isArray(val)?`<select>${val.map((s,i)=>`<option value="${i}">${s}</option>`).join('')}</select>`:typeof val==='string'?`<input value="${val}" inputmode="numeric" maxlength="32">`:`<input type="${step==='slider'?'range':'number'}" value="${val}" min="${lo}" max="${hi}" step="${step==='slider'?'0.001':step||'any'}">`;
      return `<label>${name}${el}</label>`;
    }).join('')+'</div>'+presets.map(([s],i)=>`<button type="button" data-set="${i}">${s}</button>`).join('')+'<div class="readout" aria-live="polite"></div>';
    const inputs=[...root.querySelectorAll('input,select')],panel=root.querySelector('.readout');
    function paint(){
      for(const x of inputs) if(x.value===''||!x.validity.valid){
        panel.innerHTML=out(x.type==='number'?'请输入 '+x.min+' 到 '+x.max+' 之间的有效数值。':'请填写完整条件。');return;
      }
      const args=inputs.map(el=>el.type==='text'?el.value:+el.value);
      panel.innerHTML=run(...args);
    }
    inputs.forEach(x=>x.addEventListener('input',paint));
    root.querySelectorAll('button').forEach(b=>b.onclick=()=>{
      presets[b.dataset.set].slice(1).forEach((x,i)=>{inputs[i].value=x;});paint();
    });paint();
    if(root.dataset.preset!=null && document.body.dataset.course==='communication-principles'){
      root.querySelectorAll('button[data-set]')[Number(root.dataset.preset)]?.click();
    }
  }
  function axes(label='时间 / s') {
    return ln(42,24,42,219)+ln(42,219,480,219)+txt(38,238,'0')+txt(480,241,label,'end');
  }
  const labs={
    ber(){
      // Complementary error function for nonnegative arguments, evaluated in Horner form.
      function erfc(x){
        const t=1/(1+.5*x);
        const coefficients=[1.00002368,.37409196,.09678418,-.18628806,.27886807,-1.13520398,1.48851587,-.82215223,.17087277];
        return t*exp(-x*x-1.26551223+t*coefficients.reduceRight((s,c)=>c+t*s,0));
      }
      form([['输入信噪比 r（线性值）',10,.01,120]],
        [['10 dB',10],['7-9 · r=20',20],['7-10 · 相干 2DPSK',7.568352619],['7-10 · 差分相干',Math.log(5000)]],r=>{
          const prob=k=>.5*erfc(sqrt(r/k)), show=x=>x.toExponential(4);
          const q=prob(1);
          const rows=[['调制','相干','非相干或差分相干'],
            ...['2ASK','2FSK','2PSK','2DPSK'].map((name,j)=>{
              const k=[4,2,1,1][j];
              return [name,show(j===3?2*q*(1-q):prob(k)),j===2?'—':show(.5*exp(-r/k))];
            })];
          return out(`r = ${f(r,6)}　·　${f(10*log10(r),3)} dB`)+table(rows)+
            p('按表 7-1 的等概模型。相干前三行算 ½erfc(√(r/k))，k 依次为 4、2、1。相干 2DPSK 按独立判错算 2p(1−p)，p 为相干 2PSK 的误码率。')+
            p('右列按 ½exp(−r/k) 计算，2ASK、2FSK、2DPSK 的 k 依次为 4、2、1。包络检波 2ASK 用高信噪比近似。数值中的 e−n 代表乘以 10 的负 n 次方。')+
            p(`按 7-10 的噪声功率 0.8 nW，当前信号功率为 ${f(.8*r,5)} nW。相干 2DPSK 在小误码率下可近似取 2p=${show(2*q)}。`);
        });
    },
    fold(){
      form([['码元率 / Bd',1200,1,1e6],['滚降 α',.4,0,1,'slider']],
        [['α=0.4',1200,.4],['全滚降',1200,1],['理想矩形',1200,0]],(r,a)=>{
          function gain(x){
            if(!a)return x===.5?.5:x<.5?1:0;
            return (1+cos(PI*min(1,max(0,(x-(1-a)/2)/a))))/2;
          }
          const draw=(flip,c)=>a?curve(x=>[42+416*x,181-124*gain(flip?1-x:x)],c,400):
            path([[42,flip?181:57],[250,flip?181:57],[250,flip?57:181],[458,flip?57:181]],c);
          const chart=ln(42,33,42,181)+ln(42,181,458,181)+ln(250,56,250,184)+
            txt(24,62,1)+txt(42,205,0)+txt(250,205,'Rₛ/2')+txt(458,205,'Rₛ')+
            txt(250,25,'两路相加 = 1')+draw(false,green)+draw(true,orange)+ln(42,57,458,57,blue,'4 3')+dot(250,119,blue);
          return out(`α = ${a}　·　单边带宽 ${f(r*(1+a)/2)} Hz`)+svg(218,chart,'归一化基带频率响应和相邻频谱的互补关系')+
            p(`绿色为原响应，橙色为右移一个码元率的副本。半高点 ${f(r/2)} Hz，蓝虚线为叠加值。带宽越大，过渡越平缓。矩形边缘取半高。`)+
            p(`这里用升余弦演示互补。6-13 的直线过渡也有同一性质。频带利用率为 2/(1+α)≈${f(2/(1+a))} Bd/Hz。`);
        });
    },
    rate(){
      form([['码元率 / Bd',2400,1,1e8],['进制 M',8,2,1024,1],['滚降 α',0.25,0,1]],
        [['八进制',2400,8,0],['升余弦',4800,2,.25],['32 路 PCM',2048000,2,0],['6-14',1200,4,.4],['7-16',2400,2,.4],['7-17',1600,8,1]],(r,m,a)=>{
        const b=log2(m);if(!Number.isInteger(b))return out('固定整数位映射请用 2、4、8、16 等 2 的整数次幂。');
        return out(`每格 ${b} bit　·　每秒 ${f(b*r)} bit`)+p(`M=2 的 ${b} 次方。等概独立且无冗余时，Rᵦ=${r}×${b}=${f(b*r)} bit/s。码元间隔为 ${f(1e6/r,6)} μs。`)+table([['问的是哪种带宽','怎么算','Hz'],['理想基带最低单边','Rₛ/2',f(r/2)],['升余弦基带单边','(1+α)Rₛ/2',f((1+a)*r/2)],['矩形 ASK/PSK 主瓣','2Rₛ',f(2*r)]])+p('最后一行单独按每个码元占满一格的矩形脉冲算两个第一零点之间的宽度。');
      });
    },
    pcm(){
      form([['样值 / 最小单位',635,-2048,2048]], [['+635',635],['−10.55 V 换算后',-1688],['试试边界',640],['课堂 +1270',1270],['10-11',-312],['10-18',112]],x=>{
        const edges=[0,16,32,64,128,256,512,1024,2048],s=x<0?-1:1;
        const j=min(7,edges.findLastIndex(v=>v<=abs(x))),step=(edges[j+1]-edges[j])/16;
        const k=min(15,floor((abs(x)-edges[j])/step)),lo=edges[j]+step*k,mid=s*(lo+step/2);
        const code=(s>0?'1':'0')+bin(j,3)+bin(k,4);
        const left=40+420*k/16;
        return out(`码字 ${code}　·　重建 ${mid}　·　输入减中点 ${f(x-mid)}`)+
          p(`取正 1 负 0，段号从 0 起，不作传输位翻转。幅值 ${abs(x)} 在段 ${j}，段宽除以 16 得步长 ${step}。格号为 ⌊(${abs(x)}−${edges[j]})/${step}⌋=${k}。`)+
          svg(107,txt(250,25,`当前段的 16 格 · 选中格号 ${k}`)+range(16,i=>`<rect x="${40+420*i/16}" y="40" width="25" height="28" fill="${i===k?orange:'#badccf'}"/>`).join('')+txt(40,91,edges[j])+txt(460,91,edges[j+1])+dot(left+13,54,'white',3),'段内量化格')+
          p(`幅值格 [${lo}, ${lo+step})，靠零边界带符号为 ${s*lo}，输入减该边界为 ${f(x-s*lo)}。码组为 ${code[0]} / ${bin(j,3)} / ${bin(k,4)}。`)+
          table([['段号','范围','步长','段码'],...range(8,i=>[i,`[${edges[i]}, ${edges[i+1]})`,(edges[i+1]-edges[i])/16,bin(i,3)])],j+1)+
          p(`靠零边界幅值的 11 位码为 ${bin(lo,11)}。中点幅值按半单位写 12 位码为 ${bin(abs(mid)*2,12)}。`)+
          p(`满量程若为 ±12.8 V，当前译码电压 ${f(mid*.00625,7)} V。若按 10-18 假设的 ±10 V，则为 ${f(mid*10/2048,9)} V。端点幅度 2048 按末格限幅。`);
      });
    },
    line(){
      form([['输入 1～32 位二进制数','10000110000'],['参考非零极性',['负（首个 1 为正）','正（首个 1 为负）']]], [['奇偶各一次','10000110000',0],['八连零','00000000',0],['自测','11000010110000000011',0],['6-7','1011000000000101',0],['6-8','101100101',0]],(bits,pre)=>{
        if(!/^[01]{1,32}$/.test(bits))return out('只能填写 0 或 1，最多 32 位。');
        let sign=pre?1:-1,ones=0,am=sign,cm=false;
        const symbol=v=>v>0?'+':'−',h=[],notes=[],b=[...bits];
        const ami=b.map(x=>x==='1'?symbol(am*=-1):'0');
        const cmi=b.map(x=>x==='0'?'01':(cm=!cm)?'11':'00');
        for(let i=0;i<bits.length;i++){
          if(bits[i]==='1'){h.push(symbol(sign*=-1));ones++;continue;}
          if(!bits.startsWith('0000',i)){h.push('0');continue;}
          const odd=ones%2; if(!odd)sign*=-1;
          const sp=s=>`<b class="special">${s}${symbol(sign)}</b>`;
          h.push(odd?'0':sp('B'),'0','0',sp('V'));
          notes.push(`第 ${i+1}～${i+4} 位前已有 ${ones} 个普通 1，换成 ${odd?'000V':'B00V'}，V 取 ${symbol(sign)}。`);
          ones=0;i+=3;
        }
        return out('HDB3 共 '+notes.length+' 处替换 · 每行 '+b.length+' 个码元')+p('横向滑动查看全部位。HDB3 从上个 V 之后开始数普通 1，CMI 的第一个 1 约定为 11。')+table([['位序',...b.map((_,i)=>i+1)],['输入',...b],['AMI',...ami],['HDB3',...h],['CMI',...cmi]])+(notes.map(p).join('')||p('没有四个连续的零，HDB3 和 AMI 一致。'));
      });
    },
    wave(){
      form([['原始比特（最多 10 位）','110101'],['载波周期 / 格',2,1,5,1],['参考位',['0','1']]], [['看开关键控','0100110',2,0],['看差分','110101',2,0]],(s,n,ref)=>{
        if(!/^[01]{1,10}$/.test(s))return out('请输入 1～10 位 0 或 1。');
        const a=[...s].map(Number),b=a.map(x=>(ref^=x)),w=405/s.length;
        let g=range(a.length+1,i=>ln(75+i*w,33,75+i*w,284,gray,'4 3')).join('');
        g+=a.map((v,i)=>txt(75+(i+.5)*w,22,v)).join('');
        [a,a.map(v=>1-2*v),b.map(v=>1-2*v)].forEach((values,k)=>{
          const y=73+84*k;
          g+=txt(5,y+4,['2ASK','2PSK','2DPSK'][k],'start',14)+ln(75,y,480,y);
          g+=path(values.flatMap((v,i)=>range(48*n+1,j=>[75+w*(i+j/(48*n)),y-30*v*cos(2*PI*j/48)])),[green,blue,orange][k],2);
        });
        return out(`相对码 ${b.join('')}　·　每格 ${n} 个载波周期`)+svg(296,g,'三种调制方式逐格对照')+p('竖虚线分隔码元。2ASK 的 0 静默，2PSK 的 1 从负峰开始，2DPSK 的输入 1 使相位相对前一格翻转。')+p('相对相位序列为 '+b.map(v=>v?'π':'0').join('、')+'。每个码元延迟一格与自身相乘，积分后符号即可提示相位是否翻转。');
      });
    },
    capacity(){
      form([['初始带宽 / kHz',3,.1,1000],['初始信噪比（线性）',7,.01,10000],['带宽倍数',2,1,20]], [['加倍',3,7,2],['加到 10 倍',3,7,10]],(b,r,m)=>{
        const C=b*log2(1+r),fixed=b*m*log2(1+r/m);
        return out(`原容量 ${f(C)} kbit/s　·　新带宽 ${f(b*m)} kHz`)+table([['保持条件','新信噪比','新容量 kbit/s'],['信噪比固定',r,f(m*C)],['功率和 N₀ 固定',f(r/m),f(fixed)]])+p(`第二种情形下带内噪声变为原来的 ${m} 倍，故新容量为 ${f(b*m)}×log₂(1+${f(r/m)}) kbit/s。带宽无限增大时趋近 ${f(b*r/Math.LN2)} kbit/s。`);
      });
    },
    disturb(){
      root.innerHTML=svg(219,
        txt(14,127,'R')+arrow(26,122,63,122)+node(75,122)+arrow(87,122,120,122)+box(120,122,90,'K₁K₂ / s')+
        arrow(210,122,254,122)+node(266,122)+arrow(278,122,317,122)+box(317,122,97,'K₃/(Ts+1)')+arrow(414,122,475,122)+txt(488,126,'C')+
        ln(443,122,443,190)+ln(443,190,75,190)+arrow(75,190,75,134)+txt(54,151,'−')+txt(54,111,'+')+
        txt(266,19,'N')+ln(266,24,266,43)+box(244,60,44,'Kₙ')+arrow(266,77,266,110)+txt(247,96,'+')+txt(245,141,'+')+
        arrow(266,33,178,33)+box(121,33,57,'Gₙ')+ln(121,33,75,33)+arrow(75,33,75,110)+txt(54,89,'−')+dot(266,33,green,3)+dot(443,122,green,3),'两输入负反馈框图。扰动在第一个比较点相减，在第二个相加。');
    },
    loop(){
      form([['前向系数 A（G=A/s）',100,1,1000],['负反馈系数 H',.1,.01,5],['相对误差带',['5%','2%']]], [['旧卷条件',100,.1,0],['增大反馈',100,.3,0],['单位反馈',100,1,0]],(A,H,z)=>{
        const T=1/(A*H),k=1/H,delta=z?.02:.05,ts=-Math.log(delta)*T;
        const end=5*T,x=42+428*ts/end,y=219-150*(1-delta);
        const diagram=txt(13,52,'R')+arrow(24,46,64,46)+node(76,46)+arrow(88,46,181,46)+box(181,46,102,A+'/s')+arrow(283,46,466,46)+txt(483,51,'C')+ln(400,46,400,108)+arrow(400,108,283,108)+box(181,108,102,'H = '+H)+ln(181,108,76,108)+arrow(76,108,76,58)+txt(55,73,'−')+txt(55,34,'+')+txt(133,37,'E');
        return svg(141,diagram,'一阶负反馈结构图')+out(`终值 ${f(k)}　·　T=${f(T,6)} s　·　调节时间 ${f(ts,6)} s`)+
          svg(253,axes('时间 / s')+`<rect x="42" y="${69-150*delta}" width="428" height="${300*delta}" fill="#c3e4d2"/>`+
          txt(45,30,'输出 c(t)','start')+txt(475,50,'终值 '+f(k),'end')+curve(t=>[42+428*t,219-150*(1-exp(-end*t/T))])+ln(x,219,x,y,orange,'4 4')+dot(x,y)+txt(min(390,max(112,x)),195,'tₛ = '+f(ts,6)+' s')+txt(470,215,f(end),'end'),'单位阶跃响应和误差带')+
          p(`闭环为 ${A}/(s+${f(A*H)})。单位阶跃响应为 ${f(k)}×[1−exp(−${f(A*H)}t)]。浅绿区域是终值的 ±${100*delta}%，橙点是第一次进入该带的时刻。`);
      });
    },
    response(){
      form([['阻尼比 ζ（欠阻尼）',.5,.02,.99],['自然角频率 / rad·s⁻¹',4,.01,100]], [['旧卷阻尼比',.5,.2],['容易振荡',.18,4],['增大阻尼',.8,4]],(z,w)=>{
        const wd=w*sqrt(1-z*z),tp=PI/wd,mp=exp(-z*w*tp),end=tp*3.5;
        const g=curve(t=>[42+428*t,219-96*(1-exp(-z*w*t*end)*(cos(wd*t*end)+z*w/wd*sin(wd*t*end)))]);
        return out(`峰值时间 ${f(tp)} s　·　超调 ${f(100*mp,3)}%`)+svg(258,axes()+ln(42,123,474,123,gray,'4 3')+txt(30,128,'1')+g+dot(42+428/3.5,219-96*(1+mp))+txt(475,29,'横轴终点 '+f(end,3)+' s','end')+txt(42+428/3.5,239,f(tp,3)),'标准二阶阶跃响应与第一峰值')+p(`ωd=ωₙ√(1−ζ²)=${f(wd)} rad/s。峰值时间 π/ωd，超调比例 exp(−ζωₙtₚ)。为显示振荡，横轴会随峰值时间缩放。`);
      });
    },
    routh(){
      form([['分子 K',100,-10000,50000],['参数 ξ',2,0,10],['要求',['实部 < 0','实部 < −1']]], [['普通稳定',100,2,0],['移轴后',100,2,1],['下边界',61,2,1],['上边界',912,2,1],['越界',1200,2,1]],(k,z,h)=>{
        const a=f(20*z-3*h,9),b=f(100-40*z*h+3*h*h,9),c=f(k-100*h+20*z*h*h-h**3,9),d=f(a*b-c,9);
        const label=h?'z':'s',status=a>0&&b>0&&c>0&&d>0;
        const row=(n,x,y)=>[label+n,x,y];
        const rangeOK=a>0&&b>0;
        return out(`${status?'满足要求':'未达到严格要求'}　·　${rangeOK?f(k-c)+' < K < '+f(k-c+a*b):'此时不存在满足要求的 K'}`)+p(`${h?'代入 s=z−1。':'沿用原变量。'} 三次、二次、一次和常数项系数依次为 1、${a}、${b}、${c}。`)+table([['行','首列','第二列'],row('³',1,b),row('²',a,c),row('¹',!a?'另作处理':!d?'全零行':f(d/a,7),0),row('⁰',c,'—')])+p(!a?'二次行首项为零，不能直接相除。严格稳定所需的正系数条件已不满足。':!c?'常数项为零，存在边界根，不能取等号。':!d?'一次行全零，解辅助方程 '+a+label+'²+('+c+')=0，再判断对称根。':`一次行首项为 [${a}×${b}−(${c})]/${a}。首列符号依次为 ${[1,a,d/a,c].map(n=>n>0?'+':'−').join('、')}。`);
      });
    },
    locus(){
      function roots(k) {
        const d=1-4.5*k;
        if(d>=-1)return range(3,i=>[2*cos((acos(d)+2*PI*i)/3)-2,0]);
        const a=cbrt(d-sqrt(d*d-1)),u=a+1/a,v=sqrt(3)*(1/a-a)/2;
        return [[-2-u/2,v],[u-2,0],[-2-u/2,-v]];
      }
      const X=v=>351+47*v,Y=v=>213-47*v;
      const base=ln(19,Y(0),478,Y(0))+ln(X(0),14,X(0),408)+txt(476,204,'实轴','end')+txt(340,25,'虚轴','end')+
        [-6,-5,-4,-3,-2,-1,0,1,2].map(n=>ln(X(n),210,X(n),216,green)+txt(X(n),239,n)).join('')+
        [-3,-2,-1,1,2,3].map(n=>txt(342,Y(n)+5,n+'j','end')).join('')+
        [-1,1].map(s=>ln(X(-2),213,X(.35),Y(s*sqrt(3)*2.35),gray,'5 4')).join('')+
        range(3,i=>path([...range(121,j=>j/270),...range(301,j=>4/9+(12-4/9)*j/300)].map(k=>{const [x,y]=roots(k)[i];return [X(x),Y(y)];}))).join('')+
        [-3,0].map(n=>txt(X(n),Y(0)+6,'×','middle',23)).join('')+txt(X(-3),191,'二重')+txt(X(-1),191,'分离')+txt(X(-2),263,'重心 −2');
      form([['增益 K（0 至 12）',1,0,12,'slider']], [['起点',0],['分离点',.444],['稳定区',2],['虚轴交点',6],['不稳定区',10]],val=>{
        const k=val===.444?4/9:val,r=roots(k);
        return out(`K=${k===4/9?'4/9':k}　·　${k===6||k===0?'有虚轴根':k<6?'闭环稳定':'两个根进入右半平面'}`)+
        svg(426,base+r.map(([x,y])=>dot(X(x),Y(y),orange,6)).join(''),'增益变化下的三条根轨迹')+
        p('橙点为当前闭环极点，重根会重合。当前三根为 '+r.map(([x,y])=>f(x,3)+(abs(y)>.0001?(y>0?'+':'−')+f(abs(y),3)+'j':'')).join('，')+'。')+
        p('L=K/[s(1+s/3)²]。绿色显示 0≤K≤12 的轨迹，灰虚线表示两条斜渐近线。K=6 时穿过 ±3j。滑到 0.444 时精确取 4/9。');
      });
    },
    bode(){
      form([['环路 L(s)',['K / [s(1+Ts)]','K / [s²(1+Ts)²]']],['增益 K',1.414214,.1,10],['时间常数 T',1,.2,5]],[['45° 裕度',0,1.414214,1],['双积分旧卷',1,1,1]],(idx,k,t)=>{
        const m=idx+1;
        const db=w=>20*log10(k)-20*m*log10(w)-10*m*log10(1+(w*t)**2);
        const phase=w=>-m*(90+atan(w*t)*rad);
        const wc=sqrt((sqrt(1+4*t*t*k**(2/m))-1)/(2*t*t));
        const X=w=>64+102*(log10(w)+2),Y=v=>102-v*.77/m,Z=v=>249-v*.425;
        const g=range(5,i=>ln(64+102*i,18,64+102*i,409)+txt(64+102*i,431,10**(i-2))).join('')+
          [-80,-40,0,40].map(v=>ln(64,Y(v*m),472,Y(v*m),v?'#dae4df':'#8aa299')+txt(54,Y(v*m)+5,v*m,'end')).join('')+
          [0,-90,-180,-270,-360].map(v=>ln(64,Z(v),472,Z(v),v===-180?'#a78461':'#dae4df')+txt(54,Z(v)+5,v+'°','end')).join('')+
          txt(12,21,'dB','start')+txt(260,458,'角频率 ω / (rad/s) · 对数刻度')+txt(62,232,'相位','start')+
          ln(X(1/t),22,X(1/t),408,blue,'5 5')+ln(X(wc),25,X(wc),408,orange,'3 4')+
          curve(u=>[64+408*u,Y(db(10**(4*u-2)))])+curve(u=>[64+408*u,Z(phase(10**(4*u-2)))])+dot(X(wc),Y(0))+dot(X(wc),Z(phase(wc)));
        return out(`ωc≈${f(wc)} rad/s　·　γ≈${f(180+phase(wc),2)}°`)+svg(471,g,'幅值与相位对数图，橙色为 0 dB 穿越')+p(`蓝线为拐点 1/T=${f(1/t)} rad/s。橙线穿过 0 dB，在下图读取相位 ${f(phase(wc),2)}°。低频渐近斜率 −${20*m}，高频 −${40*m} dB/dec。`)+p(idx?'两重积分模型的闭环有两个右半平面极点。需结合原点绕行或用劳斯表复核。':'单积分模型的闭环特征式 Ts²+s+K，在这里的正参数范围内稳定。');
      });
    },
    nyquist(){
      form([['正频率 ω / rad·s⁻¹',1,.05,8]], [['低频',.3],['拐点',1],['高频',3]],w=>{
        const point=v=>[-1/(v*v*(1+v*v)),1/(v*(1+v*v))];
        const [x,y]=point(w),X=a=>389+57*a,Y=b=>184-57*b;
        const branch=s=>curve(u=>{const [a,b]=point(.38*pow(70,u));return [X(a),Y(s*b)];},s>0?green:blue);
        const g=ln(18,184,473,184)+ln(389,12,389,357)+txt(471,171,'实轴','end')+txt(379,22,'虚轴','end')+
          branch(1)+branch(-1)+arrow(X(point(.52)[0]),Y(point(.52)[1]),X(point(.56)[0]),Y(point(.56)[1]))+
          arrow(X(point(-.56)[0]),Y(point(-.56)[1]),X(point(-.52)[0]),Y(point(-.52)[1]))+
          txt(102,35,'正频支 · 向原点')+txt(115,346,'负频支 · 离开原点')+
          txt(X(-1),Y(0)+5,'×','middle',22)+txt(X(-1),210,'−1')+txt(407,208,'0')+
          (X(x)>=10&&Y(y)>6?dot(X(x),Y(y)):'');
        return out(`L(jω)≈${f(x,6)} + j${f(y,6)}`)+svg(373,g,'奈氏曲线有限窗口。完整围线需加原点绕行对应的大圆。')+p('取 K=T=1，L=1/[s²(1+s)]。'+(X(x)<10||Y(y)<=6?'该点已超出显示窗口。':'橙点标出当前正频位置。')+'正频支在第二象限，负频支与它共轭。')+p('图只画有限窗口。原点右侧的小半圆映成顺时针一整圈大弧，在窗口外。正负频支合计再贡献一圈，故完整像对 −1 顺时针净绕两圈。');
      });
    }
  };
  labs[root.dataset.lab]();
};
