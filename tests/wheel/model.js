let a = 0, running = false;
const increment = 15, targets = [...$('wheel').children].slice(0,3);
function draw() { $('wheel').setAttribute('transform', 'rotate('+a+')'); }
function setRun(value) { running = value; }
function frame() {
  if (running) { a += 1; draw(); }
  requestAnimationFrame(frame);
}
frame();
