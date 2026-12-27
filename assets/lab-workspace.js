// Opt-in laboratory retention. Store the small simulation model, never DOM/HTML,
// keystroke history or free-form study notes. One entry per course in this tab.
window.LabWorkspace = (() => {
  'use strict';
  const integer=(v,lo,hi)=>Number.isSafeInteger(v)&&v>=lo&&v<=hi;
  const has=(v,list)=>list.includes(v);
  function mount(getModel,restoreModel) {
    const slug=document.body.dataset.course;
    const key='study-shelf:'+slug+':lab-v1';
    const details=Array.from(document.querySelectorAll('main details')).slice(0,32);
    let loaded=null;
    try {
      const raw=sessionStorage.getItem(key);
      if(raw&&raw.length<=4096) { const data=JSON.parse(raw); if(data&&data.v===1)loaded=data; }
    } catch(_) {}
    function attach(){
      // The shared course-flow script restores ordinary form fields on a ticket
      // return. Reconcile the *applied* model afterwards (drafts can differ).
      if(loaded) {
        try { if(loaded.model && typeof loaded.model==='object') restoreModel(loaded.model); } catch(_) {}
        if(Array.isArray(loaded.open))details.forEach((d,i)=>{d.open=loaded.open.includes(i)});
      }
      const save=()=>{
        try {
          const raw=JSON.stringify({v:1,model:getModel(),open:details.flatMap((d,i)=>d.open?[i]:[])});
          if(raw.length<=4096)sessionStorage.setItem(key,raw);
        } catch(_) {}
      };
      for(const name of ['input','change','click'])document.addEventListener(name,save);
      for(const el of details)el.addEventListener('toggle',save);
      window.addEventListener('pagehide',save);
    }
    if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',attach,{once:true});else attach();
  }
  return Object.freeze({mount,integer,has});
})();
