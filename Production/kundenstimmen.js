(() => {
  const section = document.querySelector('.home-testimonials');
  if (!section) return;
  const quotes = [...section.querySelectorAll('.home-testimonial')];
  const controls = section.querySelector('.home-testimonials__controls');
  const dots = [...controls.querySelectorAll('[data-quote-index]')];
  let current = 0;

  function show(index) {
    current = (index + quotes.length) % quotes.length;
    quotes.forEach((quote, position) => {
      const active = position === current;
      quote.setAttribute('aria-hidden', String(!active));
      if (active) dots[position].setAttribute('aria-current', 'true');
      else dots[position].removeAttribute('aria-current');
    });
  }

  controls.addEventListener('click', event => {
    const button = event.target.closest('button');
    if (!button) return;
    const { quoteIndex, quoteStep } = button.dataset;
    show(quoteIndex === undefined ? current + Number(quoteStep) : Number(quoteIndex));
  });
  controls.hidden = false;
})();
