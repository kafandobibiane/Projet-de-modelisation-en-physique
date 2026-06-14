const animationId_sim = {id:null};
let t_sim = 0;
let c_sim = 1;
const dt_sim = 0.02;
let estEnPause_sim = false;

function resizeCanvasForHiDPI(canvas){
  const dpr = window.devicePixelRatio || 1;
  const rect = canvas.getBoundingClientRect();
  canvas.width = Math.round(rect.width * dpr);
  canvas.height = Math.round(rect.height * dpr);
  canvas.style.width = rect.width + 'px';
  canvas.style.height = rect.height + 'px';
  const ctx = canvas.getContext('2d');
  ctx.setTransform(dpr,0,0,dpr,0,0);
  return {w:rect.width,h:rect.height,ctx};
}

function drawSimulation(canvas,t,c,couleur){
  const {w,h,ctx} = resizeCanvasForHiDPI(canvas);
  ctx.clearRect(0,0,w,h);
  // equilibrium dashed line
  ctx.save();
  ctx.setLineDash([6,6]);ctx.strokeStyle = '#E6EEF6';ctx.lineWidth = 1;ctx.beginPath();ctx.moveTo(10,h/2);ctx.lineTo(w-10,h/2);ctx.stroke();ctx.setLineDash([]);
  // draw curve
  ctx.beginPath();ctx.strokeStyle = couleur;ctx.lineWidth = 2;
  const margin = 20;
  for(let i=0;i<=w;i++){
    const x = i/(w);
    const u = Math.sin(Math.PI*x)*Math.cos(Math.PI*c*t);
    const y = h/2 - u*(h/2 - margin);
    if(i===0) ctx.moveTo(0,y); else ctx.lineTo(i,y);
  }
  ctx.stroke();
  // endpoints
  ctx.fillStyle = '#000'; ctx.beginPath(); ctx.arc(0,h/2,4,0,2*Math.PI); ctx.fill(); ctx.beginPath(); ctx.arc(w-1,h/2,4,0,2*Math.PI); ctx.fill();
  ctx.restore();
}
function lancerSimulation(){
  if(animationId_sim.id) cancelAnimationFrame(animationId_sim.id);
  estEnPause_sim = false;
  const canvas = document.getElementById('canvas-simulation');
  function loop(){
    if(!estEnPause_sim){
      t_sim += dt_sim; if(t_sim>4) t_sim = 0;
      drawSimulation(canvas,t_sim,c_sim,'#2563EB');
      document.getElementById('time-display').textContent = `t = ${t_sim.toFixed(3)} s`;}
    animationId_sim.id = requestAnimationFrame(loop);
  }
  loop();
}
function togglePauseSim(){estEnPause_sim = !estEnPause_sim}
function resetSim(){t_sim = 0;const canvas=document.getElementById('canvas-simulation');drawSimulation(canvas,t_sim,c_sim,'#2563EB');document.getElementById('time-display').textContent='t = 0.000 s'}
window.addEventListener('DOMContentLoaded',()=>{
  const btnStart=document.getElementById('start-sim');const btnPause=document.getElementById('pause-sim');const btnReset=document.getElementById('reset-sim');
  btnStart.addEventListener('click',lancerSimulation);btnPause.addEventListener('click',togglePauseSim);btnReset.addEventListener('click',resetSim);
  const slider=document.getElementById('slider-c');const cVal=document.getElementById('c-value');slider.addEventListener('input',(e)=>{c_sim=parseFloat(e.target.value);cVal.textContent=c_sim});
  resetSim();
  const sections = document.querySelectorAll('main section');
  const navLinks = document.querySelectorAll('nav a');
  const obs = new IntersectionObserver(entries=>{entries.forEach(entry=>{if(entry.isIntersecting){navLinks.forEach(a=>a.classList.toggle('active',a.getAttribute('href')===`#${entry.target.id}`))}})},{threshold:0.6});
  sections.forEach(s=>obs.observe(s));
  const back=document.getElementById('back-to-top');window.addEventListener('scroll',()=>{back.style.display = window.scrollY>300 ? 'block' : 'none'});back.addEventListener('click',()=>window.scrollTo({top:0,behavior:'smooth'}));
  document.querySelectorAll('pre').forEach(pre=>{
    const btn=document.createElement('button');btn.textContent='Copier';btn.className='copy-btn';
    btn.addEventListener('click',async ()=>{const code=pre.innerText;await navigator.clipboard.writeText(code);btn.textContent='Copie';setTimeout(()=>btn.textContent='Copier',2000)});
    pre.prepend(btn);
  });
  const animationId_exp = {id:null};
  let t_exp = 0;let estEnPause_exp = false;
  const casExperiences = [{c:1,couleur:'#0D1B2A',canvasId:'canvas-cas1'},{c:2,couleur:'#2563EB',canvasId:'canvas-cas2'},{c:5,couleur:'#93C5FD',canvasId:'canvas-cas3'}];
  function loopExp(){if(!estEnPause_exp){t_exp += 0.02; if(t_exp>4) t_exp=0;casExperiences.forEach(cas=>{const canvas=document.getElementById(cas.canvasId);drawSimulation(canvas,t_exp,cas.c,cas.couleur)});}animationId_exp.id=requestAnimationFrame(loopExp)}
  document.getElementById('start-all').addEventListener('click',()=>{if(animationId_exp.id) cancelAnimationFrame(animationId_exp.id);estEnPause_exp=false;loopExp()});
  document.getElementById('pause-all').addEventListener('click',()=>{estEnPause_exp=!estEnPause_exp});
});