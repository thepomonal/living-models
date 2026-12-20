targets.forEach((part, i) => {
  part.setAttribute('tabindex','0');
  part.setAttribute('aria-label',units[i][0]);
  part.setAttribute('role','button');
  part.onclick = () => selectUnit(i);
  part.onkeydown = e => {
    if (['Enter',' '].includes(e.key)) { e.preventDefault(); selectUnit(i); }
  };
});

// Silent audio fixture exercises consent without a soundtrack.
const sound = document.createElement('button');
sound.id = 'soundToggle';
document.body.append(sound);
let context;
bindSound(sound, () => {
  context ||= new AudioContext();
  return context.resume();
}, () => context.suspend());
