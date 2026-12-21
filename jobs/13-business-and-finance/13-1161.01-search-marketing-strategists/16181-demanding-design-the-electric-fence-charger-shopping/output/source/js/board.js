// Draws the ruler, note positions and fold line from the live artboard, so heights shown are measured, not typed.
function layout(){
  document.querySelectorAll('.stage').forEach(st=>{
    const art=st.querySelector('.art'),rul=st.querySelector('.ruler'),bad=st.querySelector('.badges'),notes=st.querySelector('.notes');
    if(!art)return; const A=art.getBoundingClientRect();
    st.querySelectorAll('.rk,.badges>.badge,.fold').forEach(e=>e.remove());
    const y=e=>e.getBoundingClientRect().top-A.top;
    if(rul)art.querySelectorAll('[data-comp]').forEach(e=>{const r=e.getBoundingClientRect();const d=document.createElement('div');d.className='rk';d.style.top=(r.top-A.top)+'px';
      d.innerHTML=`<b>${e.dataset.comp}</b><span>${Math.round(r.height)} / ${Math.round(r.bottom-A.top)}</span>`;
      if(r.height<32&&!0)d.style.paddingTop='1px';rul.appendChild(d)});
    if(art.dataset.fold&&rul){const f=document.createElement('div');f.className='fold';f.style.top=art.dataset.fold+'px';f.style.left='auto';f.style.right='0';f.style.width='13px';f.innerHTML=`<span style="top:4px;right:72px">FOLD ${art.dataset.fold}</span>`;rul.appendChild(f);
      const g=document.createElement('div');g.className='fold';g.style.top=art.dataset.fold+'px';g.style.width='54px';bad.appendChild(g);}
    if(!notes)return;
    const cols=+notes.dataset.cols||1,W=notes.clientWidth,gap=16,cw=(W-gap*(cols-1))/cols,bot=Array(cols).fill(0),used=[];
    [...notes.querySelectorAll('.note')].map(n=>{const t=art.querySelector(`[data-n="${n.dataset.for}"]`);return{n,t,ty:t?y(t)+Math.min(t.getBoundingClientRect().height/2-12,18):0}}).sort((a,b)=>a.ty-b.ty||(+a.n.dataset.for)-(+b.n.dataset.for)).forEach(o=>{
      o.n.style.width=cw+'px';let k=0;for(let i=1;i<cols;i++)if(Math.max(bot[i],o.ty-10)<Math.max(bot[k],o.ty-10))k=i;
      const top=Math.max(bot[k],Math.max(0,o.ty-10));o.n.style.top=top+'px';o.n.style.left=k*(cw+gap)+'px';bot[k]=top+o.n.offsetHeight+12;
      if(o.t&&bad){let by=o.ty;while(used.some(u=>Math.abs(u-by)<25))by+=1;used.push(by);const b=document.createElement('span');b.className='badge';b.textContent=o.n.dataset.for;b.style.top=by+'px';bad.appendChild(b)}});
    notes.style.height=Math.max(...bot)+'px';
  });
  document.body.dataset.ready='1';
}
document.fonts.ready.then(()=>Promise.all([...document.images].map(i=>i.complete?0:new Promise(r=>{i.onload=i.onerror=r})))).then(layout);
