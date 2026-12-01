(() => {
  const links = document.querySelectorAll('.service-index__module');
  function updateCurrentChapter() {
    for (const link of links) {
      if (link.hash === window.location.hash) link.setAttribute('aria-current', 'location');
      else link.removeAttribute('aria-current');
    }
  }
  window.addEventListener('hashchange', updateCurrentChapter);
  updateCurrentChapter();
})();
