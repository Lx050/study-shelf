(() => {
 try{
 const r=JSON.parse(localStorage.getItem('cn.resume.v1')||'null');
 if(!r||!/^homework\.html\?v=network-flow-3#[a-z0-9]+(?:\/(?:learn|tasks|live))?$/.test(r.href))return;
 const c=document.getElementById('resume-card'),a=document.getElementById('resume-link');
 a.href=r.href;document.getElementById('resume-title').textContent=(r.names||'')+' · '+r.title;c.hidden=false;
 }catch(e){}
})();
