(() => {
  const graphic = document.querySelector('.signature-flow');
  const highlight = document.querySelector('.hero h1 .mark');
  const motion = window.matchMedia('(prefers-reduced-motion: reduce)');
  if (!graphic || !highlight) return;

  const menu = document.querySelector('.site-header .nav');
  if (menu) {
    const alignGraphic = () => {
      graphic.style.setProperty('--signature-menu-width', `${menu.getBoundingClientRect().width}px`);
    };
    alignGraphic();
    const observer = new ResizeObserver(alignGraphic);
    observer.observe(menu);
  }

  const paths = [...graphic.querySelectorAll('path')];
  // M, C, S, C. The last curve starts at the centre of the yellow ring.
  const initial = [
    [8, 70, 64, 8, 84, 206, 136, 165, 206, 46, 262, 112, 316, 186, 358, 21, 412, 78],
    [8, 114, 67, 204, 96, 20, 142, 92, 211, 222, 262, 146, 320, 68, 368, 134, 412, 103],
    [8, 153, 68, 222, 100, 53, 155, 130, 207, 214, 262, 158, 320, 99, 360, 212, 412, 146],
    [8, 190, 72, 86, 109, 257, 166, 203, 218, 91, 262, 173, 311, 270, 366, 122, 412, 178],
    [8, 225, 67, 289, 98, 144, 155, 189, 206, 268, 262, 201, 314, 135, 362, 241, 412, 217],
    [8, 271, 67, 173, 107, 298, 170, 263, 224, 191, 262, 237, 317, 286, 365, 205, 412, 250],
  ];
  if (paths.length !== initial.length) return;

  const original = paths.map(path => path.getAttribute('d'));
  const final = original.map(shape => {
    const values = shape.match(/-?\d+(?:\.\d+)?/g).map(Number);
    const [startX, startY, endX, endY] = values.slice(-4);
    const third = (endX - startX) / 3;
    return [...values.slice(0, -2), startX + third, startY, endX - third, endY, endX, endY];
  });

  function ease(time, start, end) {
    const fraction = Math.max(0, Math.min(1, (time - start) / (end - start)));
    return fraction * fraction * (3 - 2 * fraction);
  }

  const animationStart = 80;

  function draw(time) {
    const left = ease(time, animationStart, 1880);
    const middle = ease(time, 340, 2370);
    const right = ease(time, 740, 2800);
    paths.forEach((path, index) => {
      const point = initial[index].map((value, coordinate) => {
        const progress = coordinate < 8 ? left : coordinate < 12 ? middle : right;
        return (value + (final[index][coordinate] - value) * progress).toFixed(2);
      });
      path.setAttribute('d', `M ${point.slice(0, 2).join(' ')} C ${point.slice(2, 8).join(' ')} S ${point.slice(8, 12).join(' ')} C ${point.slice(12).join(' ')}`);
    });
    highlight.style.setProperty('--signature-highlight', `${100 * ease(time, animationStart, 2820)}%`);
  }

  let frame = null;

  function finish() {
    cancelAnimationFrame(frame);
    frame = null;
    paths.forEach((path, index) => path.setAttribute('d', original[index]));
    highlight.classList.remove('signature-highlight');
    highlight.style.removeProperty('--signature-highlight');
  }

  function play() {
    if (motion.matches || frame !== null) return;

    highlight.classList.add('signature-highlight');
    draw(0);
    let start;

    function tick(now) {
      start ??= now;
      const time = (now - start) * 1.62;
      if (time >= 2820) {
        finish();
        return;
      }
      draw(time);
      frame = requestAnimationFrame(tick);
    }

    frame = requestAnimationFrame(tick);
  }

  motion.addEventListener('change', event => {
    if (event.matches && frame !== null) finish();
  });
  graphic.addEventListener('pointerenter', event => {
    if (event.pointerType === 'mouse') play();
  });
  play();
})();
