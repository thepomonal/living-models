// Both families keep their own open, dismiss and navigation semantics.
(() => {
  const dialog = document.getElementById('deck');
  const trigger = document.getElementById('info');
  const surface = document.querySelector('#field, #exhibit');
  const sync = () => {
    surface.inert = trigger.inert = !dialog.hidden;
    trigger.setAttribute('aria-expanded', String(!dialog.hidden));
    if (dialog.hidden && document.activeElement === document.body) trigger.focus();
  };
  new MutationObserver(sync).observe(dialog, {attributes:true, attributeFilter:['hidden']});
  document.addEventListener('keydown', event => {
    if (dialog.hidden || event.key !== 'Tab') return;
    const choices = [...dialog.querySelectorAll('button:not(:disabled),[tabindex="0"]')]
      .filter(node => node.getClientRects().length && getComputedStyle(node).visibility !== 'hidden');
    if (!choices.length) return;
    event.preventDefault();
    event.stopImmediatePropagation();
    const i = choices.indexOf(document.activeElement);
    const step = event.shiftKey ? -1 : 1;
    choices[(i + step + choices.length) % choices.length].focus();
  }, true);
  document.addEventListener('focusin', event => {
    if (!dialog.hidden && !dialog.contains(event.target)) dialog.querySelector('#close').focus();
  });
})();
