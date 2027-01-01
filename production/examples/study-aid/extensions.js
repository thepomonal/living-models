targets.forEach((part, i) => {
  part.setAttribute('tabindex','0');
  part.setAttribute('aria-label',units[i][0]);
  part.setAttribute('role','button');
  part.onclick = () => selectUnit(i);
  part.onkeydown = e => {
    if (['Enter',' '].includes(e.key)) { e.preventDefault(); selectUnit(i); }
  };
});

