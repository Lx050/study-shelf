/* Standalone original learning scenes. The URL and storage are course scoped. */
(() => {'use strict';
const $=s=>document.querySelector(s), slug=document.body.dataset.course;
const green='#126b54',gold='#a54818',ink='#26423a',guide='#9daf9d';
const line=(x,y,a,b,c=guide,w=1)=>'<line x1="'+x+'" y1="'+y+'" x2="'+a+'" y2="'+b+'" stroke="'+c+'" stroke-width="'+w+'"/>';
const words=(x,y,t,c=ink)=>'<text x="'+x+'" y="'+y+'" fill="'+c+'" font-size="13" text-anchor="middle">'+t+'</text>';
const rect=(x,y,w,h,c)=>'<rect x="'+x+'" y="'+y+'" width="'+w+'" height="'+h+'" fill="'+c+'" fill-opacity=".12" stroke="'+c+'" stroke-width="2"/>';
const poly=(p,c)=>'<polygon points="'+p+'" fill="'+c+'" fill-opacity=".18" stroke="'+c+'" stroke-width="2"/>';
const point=(x,y,c)=>'<circle cx="'+x+'" cy="'+y+'" r="4" fill="'+c+'"/>';
const axes=(x,y,r,t)=>line(x,y,r,y)+line(x,y,x,t);
let i=0;
const examples={
'college-physics':{steps:['静止后加速','匀速前进','前进后折返'],lesson:'每一格水平距离代表 1 秒。绿线之下且在零线上方的面积算正；零线下方算负。',calc(i){
 const [a,b]=[[0,6],[3,3],[4,-4]][i],x=40,z=300,y=107,h=v=>y-10*v;
 const change=a*b<0,mid=change?x+(z-x)*a/(a-b):z;
 const area=change?poly(x+','+y+' '+x+','+h(a)+' '+mid+','+y,green)+poly(mid+','+y+' '+z+','+h(b)+' '+z+','+y,gold):poly(x+','+y+' '+x+','+h(a)+' '+z+','+h(b)+' '+z+','+y,green);
 const displacement=a+b,dist=change?(Math.abs(a)+Math.abs(b))/2:Math.abs(displacement);
 return {svg:area+axes(x,y,324,26)+line(x,h(a),z,h(b),green,3)+words(28,h(a)-5,a)+words(302,h(b)-7,b)+words(303,178,'2 s')+words(54,18,'v (m/s)'),values:[['起速 → 末速',a+' → '+b+' m/s'],['位移',displacement+' m'],['路程',dist+' m']],why:change?'前一秒走 2 m，后一秒反向走 2 m；位移为零，路程为 4 m。':'在 2 s 内，平均速度为 ('+a+' + '+b+') / 2 m/s。'};}},
'complex-analysis':{steps:['乘 i','再乘 i','第三次乘 i','第四次乘 i'],lesson:'橙色虚线是起始向量；绿色实线是本步结果。一次乘 i 相当于绕原点逆时针转 90°。',calc(i){
 const p=[[1,1],[-1,1],[-1,-1],[1,-1],[1,1]],fmt=([a,b])=>(a===-1?'−1':'1')+(b===1?' + i':' − i');const [a,b]=p[i+1],ox=175,oy=96,sz=62;
 return {svg:line(32,oy,319,oy)+line(ox,170,ox,16)+words(318,113,'Re')+words(188,19,'Im')+'<g stroke-dasharray="4 3">'+line(ox,oy,ox+sz,oy-sz,gold,5)+'</g>'+line(ox,oy,ox+a*sz,oy-b*sz,green,2)+point(ox+a*sz,oy-b*sz,green)+words(275,37,'1+i',gold)+words(ox+a*sz,oy-b*sz+(b>0?-9:18),fmt(p[i+1]),green), values:[['上一点',fmt(p[i])],['当前复数',fmt(p[i+1])],['距原点','√2']],why:'(a,b) 变成 (−b,a)。'+(i===3?'四个直角合成一周，回到起点。':'实部、虚部随位置变化，模不变。')};}},
'engineering-drawing':{steps:['原始尺寸','只加宽','只加高'],lesson:'同一长方体，只改一个实际尺寸。三视图按同一比例、第一角画法排列；图中尺寸单位为 mm。',calc(i){
 const a=4,b=i===1?3:2,h=i===2?4:3,u=20,x=45,y=92,z=200,below=116;
 return {svg:rect(x,y-h*u,a*u,h*u,green)+rect(z,y-h*u,b*u,h*u,gold)+rect(x,below,a*u,b*u,ink)+line(x+a*u,y,z,y)+line(x,y,x,below)+words(x+a*u/2,105,'主视')+words(z+b*u/2,105,'左视')+words(x+a*u+24,below+21,'俯视'),values:[['主视：长 × 高',a+' × '+h],['俯视：长 × 宽',a+' × '+b],['左视：宽 × 高',b+' × '+h]],why:['先从主视图读出长和高，再到俯视图找宽。','宽增加了，主视轮廓不变；俯视和左视各有一条边变长。','高增加了，俯视轮廓不变；主视和左视一起变高。'][i]};}},
'signals-and-systems':{steps:['第 0 拍','第 1 拍','第 2 拍','第 3 拍'],lesson:'x=[1,2,1]，h=[1,1]，两者下标均从 0 开始，范围外取 0。绿色为各乘积，橙色为当前输出。',calc(i){
 const x=[1,2,1],h=[1,1],terms=x.map((v,k)=>v*(h[i-k]||0)),sum=terms.reduce((a,b)=>a+b,0);
 const xs=[58,127,196,282];let fig=line(24,139,327,139);
 [...terms,sum].forEach((v,k)=>{const a=xs[k],c=k===3?gold:green;fig+=line(a,139,a,139-30*v,c,5)+point(a,139-30*v,c)+words(a,127-30*v,v,c)+words(a,162,['k=0','k=1','k=2','y['+i+']'][k])});
 return {svg:fig,values:[['参与求和的三项',terms.join(' + ')],['当前输出','y['+i+'] = '+sum],['输出下标','0 到 3']],why:'取 h[n−k] 而非 h[k]；越界项为 0。'+(i===3?'合起来是 [1,3,3,1]。':'试试看下一拍有哪些非零项重叠。')};}},
'engineering-mathematics':{steps:['剪切','沿对角线翻转','压扁成线','两轴拉伸'],lesson:'两颜色标明 e₁ 和 e₂ 的像。矩阵按列给出这两条向量，行列式的绝对值给出单位方形变换后的面积。',calc(i){
 const [a,b,c,d]=[[1,1,0,1],[0,1,1,0],[1,2,0,0],[2,0,0,2]][i],det=a*d-b*c,x=71,y=153,u=46,xy=(v,w)=>[x+u*v,y-u*w];const p=xy(a,c),q=xy(b,d),z=xy(a+b,c+d);
 const svg=axes(x,y,310,21)+rect(x,y-u,u,u,guide)+poly([[x,y],p,z,q].map(v=>v.join(',')).join(' '),green)+line(x,y,...p,green,4)+line(x,y,...q,gold,2)+point(...p,green)+point(...q,gold)+words(260,28,'det = '+det);
 return {svg,values:[['第一列','('+a+', '+c+')'],['第二列','('+b+', '+d+')'],['有向面积倍率',String(det)]],why:['底和高不变；不必保持直角，也能保持面积。','面积仍为 1，但定向反转，行列式为 −1。','两列共线，面积为零；这次变换不可逆。','两轴分别变为 2 倍，面积变为 4 倍。'][i]};}}
};
const obj=examples[slug],controls=$('#controls');
if(obj){$('#lab-note').textContent=obj.lesson;const buttons=obj.steps.map((s,n)=>{const b=document.createElement('button');b.type='button';b.textContent=s;b.onclick=()=>{i=n;render()};controls.append(b);return b});
 function render(){const r=obj.calc(i);buttons.forEach((b,j)=>b.setAttribute('aria-pressed',String(i===j)));$('#lab-plot').innerHTML=r.svg;$('#lab-plot').setAttribute('aria-label',obj.steps[i]+'。'+r.values.map(v=>v.join('：')).join('；'));$('#lab-readings').replaceChildren(...r.values.map(([k,v])=>{const t=document.createElement('div'),n=document.createElement('dt'),d=document.createElement('dd');n.textContent=k;d.textContent=v;t.append(n,d);return t}));$('#lab-answer').textContent=r.why}
 render();LabWorkspace.mount(()=>({step:i}),v=>{if(LabWorkspace.integer(v.step,0,buttons.length-1)){i=v.step;render()}})}
})();
