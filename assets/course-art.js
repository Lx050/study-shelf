// Lightweight subject illustrations. Only draw covers for the visible page.
(() => {
  const palette = {
    electronics:['#073f38','#166357'], computing:['#133950','#225b73'], math:['#1f3b60','#395f85'],
    physics:['#224740','#34726a'], chemistry:['#153e50','#276976'], life:['#1b493f','#3d775f'],
    engineering:['#20394a','#436878'], earth:['#394531','#697951'], business:['#503b32','#935f42'],
    politics:['#073f38','#0b5042'], languages:['#5b3832','#995844'], heritage:['#514432','#8f6b48'],
    general:['#383b52','#66648a']
  };
  const ink = '#b3ebd5', ice = '#b3d8ff', gold = '#ffcc83', white = '#fff1d1';
  const {sin,cos,PI,exp} = Math;
  const loop = (n,fn) => Array.from({length:n}, (_,i)=>fn(i)).join('');
  const num = n => +n.toFixed(1);
  const line = (d,c=ink,o=.6,w=1) =>
    '<path d="'+d+'" stroke="'+c+'" opacity="'+o+'" stroke-width="'+w+'"/>';
  const dot = (x,y,r,c=ink,o=1) =>
    '<circle cx="'+num(x)+'" cy="'+num(y)+'" r="'+r+'" fill="'+c+'" opacity="'+o+'"/>';
  const point = (x,y,c=gold) => dot(x,y,6,c,.13)+dot(x,y,3,c,.4)+dot(x,y,1.8,white);
  const ring = (x,y,r,c=ink,o=.65) =>
    '<circle cx="'+num(x)+'" cy="'+num(y)+'" r="'+r+'" stroke="'+c+'" opacity="'+o+'"/>';
  function path(n, fn) {
    return loop(n+1,i => {
      const [x,y] = fn(i/n);
      return (i?'L':'M') + num(x)+' '+num(y);
    });
  }
  function grid() {
    return loop(18,i=>line('M'+i*15+' 0v135M0 '+i*15+'h260',ink,.11,.65));
  }
  function wave() {
    const y = x => 67-37*sin(x*.049-.4)-7*cos(x*.105);
    return grid()+line('M0 67H250',ink,.48) +
      loop(26,i=>{
        const x=i*9.3, h=y(x), c=h<67?ink:gold;
        return line('M'+num(x)+' 67V'+num(h),c,.67,.95)+dot(x,h,2,c);
      }) + line(path(95,t=>[t*245,y(t*245)]),white,.8,1.45);
  }
  function surface() {
    function project(x,y) {
      return [154+(x-y)*57,73+(x+y)*23-(x*x-y*y)*43+10*x];
    }
    return loop(2,k => loop(23,i=>{
      const fixed = i/11-1;
      return line(path(22,t=>k?project(fixed,2*t-1):project(2*t-1,fixed)),
        i===11?gold:k?ice:ink, i===11?.95:.28+.38*i/22, i===11?1.45:.82);
    })) + point(...project(0,0));
  }
  function atom() {
    let out=loop(14,i=>dot(150,66,18-i,ink,.026));
    for (const angle of [-25,35,95]) {
      out+='<g transform="translate(150 66) rotate('+angle+')">';
      out+='<ellipse rx="77" ry="24" stroke="'+ink+'" opacity=".83"/>';
      out+='<ellipse rx="81" ry="28" stroke="'+ink+'" opacity=".25" stroke-dasharray="2 3"/>';
      out+=point(62,14,gold)+'</g>';
    }
    return out+dot(149,66,6,gold,.8)+dot(147,64,3,white);
  }
  function network() {
    const nodes=[[14,67],[65,25],[99,64],[135,12],[155,82],[188,34],[210,100],[235,47],[74,117],[122,108],[184,145],[102,-17],[251,135],[252,-16]];
    let out='';
    nodes.forEach(([x,y],i)=>{
      nodes.slice(0,i).forEach(([u,v])=>{
        if(Math.hypot(x-u,y-v)<88)out+=line('M'+x+' '+y+'L'+u+' '+v,ice,.48);
      });
      out+=ring(x,y,i%3?5:8,ice,.56)+point(x,y,i%3?ink:gold);
    });
    return out;
  }
  function tree() {
    let out='';
    for(let i=0;i<4;i++){
      const n=2**i;
      for(let j=0;j<n;j++){
        const x=150+((j+.5)/n-.5)*167,y=16+i*33;
        if(i){
          const a=150+((Math.floor(j/2)+.5)*2/n-.5)*167;
          out+=line('M'+num(a)+' '+(y-26)+'L'+num(x)+' '+(y-7),ice,.62);
        }
        out+=ring(x,y,7,ice)+dot(x,y,3.5,(i+j)%3?ink:gold,.95);
      }
    }
    return out;
  }
  function molecule() {
    return [[127,52],[171,77.4],[171,26.6],[215,52],[83,77.4],[215,102.8]].map(([x,y],i)=>
      line(path(6,t=>[x+29.3*cos(2*PI*t),y+29.3*sin(2*PI*t)]),ink,.76,1.2)
      + (i%2?ring(x,y,16,ice,.56):'')
      +point(x+29.3,y,i%3?gold:ink)+dot(x-14.65,y-25.4,2,white)).join('');
  }
  function helix() {
    const p=(t,sign)=>[76+153*t+21*sign*sin(t*11),132-132*t+24*sign*sin(t*11)];
    return loop(27,i=>line(path(1,t=>p(i/26,2*t-1)),i%3?ink:gold,.67,1.15))
      +[-1,1].map(s=>line(path(75,t=>p(t,s)),ink,.87,2.3)+loop(9,i=>dot(...p(i/9,s),2.6,white,.86))).join('');
  }
  function book() {
    return '<g transform="translate(147 76) rotate(-13)">'+
      loop(10,i=>line('M-74 '+(18+i*1.4)+'q43 -11 74 13q33 -24 74 -13l-6 -60q-39 -10 -68 11q-34 -21 -68 -11z',white,.22+i*.05,.8))+
      loop(6,i=>line('M-58 '+(-21+6*i)+'q26 -4 47 8m22 0q24 -12 47 -8',gold,.61,.9))+
      line('M0 -31V43',white,.9,1.6)+'</g>';
  }
  function plot() {
    return grid()+loop(13,i=>line(path(74,t=>[33+220*t,107-86*exp(-(((t-.55)*4)**2))+i*3.3]),i===0?gold:ice,.85-i*.05))
      +line('M30 107H240M154 18V111',white,.73)+point(154,21);
  }
  function response() {
    // Unit-step response of a lightly damped second-order system.
    const y=t=>53+56*exp(-4*t)*(cos(18*t)+4/18*sin(18*t));
    return grid()+line('M20 109H245 M40 14V120',ink,.5)
      +line('M20 109H40V53H245',gold,.72,1.25)
      +line(path(125,t=>[40+205*t,y(t)]),ink,1,1.8)
      +loop(5,i=>point(40+205*(i+1)*PI/18,y((i+1)*PI/18)));
  }
  function cube() {
    const block=(x,y)=>'<g transform="translate('+x+' '+y+')">'+line('M0 -29L29 -14V17L0 32L-29 17V-14ZM-29 -14L0 1L29 -14M0 1V32',ice,.92,1.1)
      +loop(9,i=>line('M'+(i*3+1)+' '+(2-i*1.5)+'v28',ink,.36,1.1))+'</g>';
    return grid()+block(118,76)+block(181,76)+block(149.5,93)+block(149.5,42)+point(149.5,13);
  }
  function chart() {
    return grid()+loop(7,i=>line('M'+(53+i*26)+' 124v-'+[22,32,28,49,74,64,86][i]+'h14V124',white,.64,1.2))
      +line('M34 98L86 71L113 80L164 36L190 42L218 15',gold,1,1.8)+point(164,36)+point(218,15);
  }
  function ridges() {
    return loop(20,i=>line(path(64,t=>[245*t,95+i*3-63*exp(-((t-.64)**2)*15)+7*sin(t*22+i*.3)+5*cos(t*9)+3*sin(t*52)]),i===1?gold:ink,.78-i*.025))+
      dot(195,29,12,gold,.86);
  }
  function columns() {
    return line('M64 42L145 9L226 42ZM73 47H217M77 52H213M70 112H220M64 117H226',white,.85,1.5)
      +loop(5,i=>line('M'+(84+28*i)+' 52h11v55h-11zM'+(81+28*i)+' 57h17m-17 47h17',gold,.85))
      +line('M90 37L145 15L200 37Z',white,.7);
  }
  const bySubject = {electronics:wave,math:surface,computing:network,physics:atom,life:helix,
    engineering:cube,chemistry:molecule,earth:ridges,politics:ridges,heritage:columns,
    languages:book,general:book,business:chart};
  const special = {probability:plot,'data-structures':tree,'computer-organization':cube,
    'computer-architecture':cube,'database-systems':tree,'automatic-control':response,
    'computer-basics':cube,'engineering-mathematics':surface,'quantum-computing':atom};
  window.paintShelfCover = (card,c,draw) => {
    const key=c.groups[0], [deep,mid]=palette[key]||palette.electronics;
    card.style.setProperty('--deep',deep);
    card.style.setProperty('--mid',mid);
    if(!draw) return;
    const art=card.querySelector('.art');
    if(c.cover) {
      const image=new Image();
      image.alt=''; image.decoding='async'; image.src='courses/'+c.id+'/'+c.cover;
      art.classList.add(c.id==='sensors'?'chip':'photo');
      art.append(image);
    } else {
      const shape=special[c.id]||bySubject[key]||book;
      const dust=loop(40,i=>dot((i*73+21)%240,(i*i*103+5)%133,i%4?.65:1,white,.34));
      art.innerHTML='<svg viewBox="0 0 240 134" preserveAspectRatio="xMaxYMid slice" fill="none" stroke-linejoin="round">'+dust+shape()+'</svg>';
    }
  };
})();
