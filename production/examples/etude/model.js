(()=>{
const g=canvas.getContext('2d'),m=matchMedia('(prefers-reduced-motion: reduce)'),{sin,cos}=Math
let t=0,x=0,k=3,last=0,down=null
function paint(){
let w=innerWidth,h=innerHeight,d=Math.min(devicePixelRatio,2),s=Math.min(w*.32,h*.32)
if(canvas.width!==Math.round(w*d)||canvas.height!==Math.round(h*d)){canvas.width=Math.round(w*d);canvas.height=Math.round(h*d)}
g.setTransform(d,0,0,d,0,0);g.clearRect(0,0,w,h);g.translate(w*.5,h*.45);g.rotate(x+t*.09);g.globalCompositeOperation='lighter'
for(let j=0;j<148;j++){
let v=j*Math.PI/74;g.beginPath()
for(let i=0;i<=240;i++){
let u=i*Math.PI/120,q=k*u+t*.29,r=.82+.28*cos(v+q)+.17*sin(q),z=.34*sin(v+q)+.37*cos(q)
g.lineTo(s*r*cos(u),s*(.78*r*sin(u)+.62*z))}
g.strokeStyle=j%11?'rgba(72,218,186,.21)':'rgba(163,219,255,.64)';g.lineWidth=j%11?.85:1.6;g.stroke()}}
function change(){k=k===5?2:k+1;paint()}
canvas.onpointerdown=e=>{down=[e.clientX,x];canvas.setPointerCapture(e.pointerId)}
canvas.onpointermove=e=>{if(down){x=down[1]+(e.clientX-down[0])*.012;paint()}}
canvas.onpointerup=e=>{if(down&&Math.abs(e.clientX-down[0])<5)change();down=null}
canvas.onpointercancel=()=>down=null
canvas.onkeydown=e=>{if([' ','Enter'].includes(e.key))change();else if(e.key.startsWith('Arrow'))x+=['ArrowRight','ArrowUp'].includes(e.key)?.2:-.2;else return;e.preventDefault();paint()}
function frame(n){if(!m.matches&&n-last>32){t+=Math.min(.06,(n-last)/1000);last=n;paint()}requestAnimationFrame(frame)}
addEventListener('resize',paint);paint();requestAnimationFrame(frame)
})();
