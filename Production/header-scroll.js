(() => {
  const header = document.querySelector('.site-header');
  if (!header) return;

  const topEdge = 12;
  let pointerRevealed = false;

  function updateHeader() {
    header.classList.toggle('site-header--hidden', window.scrollY > 0 && !pointerRevealed);
  }

  window.addEventListener('scroll', () => {
    pointerRevealed = false;
    updateHeader();
  }, { passive: true });

  document.addEventListener('pointermove', event => {
    if (event.pointerType !== 'mouse' || window.scrollY <= 0) return;
    const shouldReveal = event.clientY <= topEdge ||
      (pointerRevealed && header.contains(event.target));
    if (shouldReveal === pointerRevealed) return;
    pointerRevealed = shouldReveal;
    updateHeader();
  }, { passive: true });

  document.documentElement.addEventListener('pointerleave', () => {
    pointerRevealed = false;
    updateHeader();
  });

  updateHeader();
})();
