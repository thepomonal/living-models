let a=0,running=false,last=0
const increment=15,targets=['#70e8c6','#88adff','#f597b5'].map((color,i)=>{
let p=document.createElementNS('http://www.w3.org/2000/svg','g')
p.setAttribute('transform','rotate('+120*i+')')
let shape='M-14 -29 C-84 -33 -78 -124 0 -124 C58 -124 98 -89 103 -39 Q104 -20 86 -10 L50 11 Q33 20 28 1 Q18 -29 -14 -29Z M-9 -54 A22 22 0 1 0 -9 -98 A22 22 0 1 0 -9 -54'
p.innerHTML='<path fill-rule="evenodd" d="'+shape+'" fill="'+color+'"/><path fill-rule="evenodd" d="'+shape+'" fill="url(#gl)"/>'
$('parts').append(p);return p})
function draw(){$('parts').setAttribute('transform','rotate('+a+')')}
function setRun(v){if(v&&matchMedia('(prefers-reduced-motion: reduce)').matches){a+=increment;draw();v=false}running=v;$('atlasRun').setAttribute('aria-pressed',v)}
function tick(n){if(running&&n-last>32){a+=matchMedia('(prefers-reduced-motion: reduce)').matches?0:1;draw();last=n}requestAnimationFrame(tick)}
requestAnimationFrame(tick)
