/* Design: entrances that wait until they are seen. SPDX-License-Identifier: GPL-3.0-only
   Optional. Load it in <head>, without defer, so that nothing shows before its entrance.
   Without it, everything in [data-scene] simply enters when the page loads. */
(() => {
  const root = document.documentElement;
  if (!('IntersectionObserver' in window)) return;
  root.classList.add('ds-motion');

  const waiting = new Set();
  const show = scene => { scene.dataset.seen = ''; waiting.delete(scene); observer.unobserve(scene); };
  const observer = new IntersectionObserver(
    entries => entries.forEach(e => { if (e.isIntersecting) show(e.target); }),
    { rootMargin: '0px 0px -12% 0px' },
  );

  /* Call it again with the new node after adding content. */
  function watch(node = document) {
    node.querySelectorAll('[data-enter="draw"], [data-stagger="draw"]').forEach(e =>
      e.querySelectorAll('path').forEach(p => p.setAttribute('pathLength', 1)));
    node.querySelectorAll('[data-scene]:not([data-seen])').forEach(s => { waiting.add(s); observer.observe(s); });
  }
  /* Leaving and returning to the page flow is what restarts a CSS animation. */
  function replay(node) {
    node.style.display = 'none';
    node.getBoundingClientRect();
    node.style.display = '';
  }
  window.dsMotion = { watch, replay };

  document.addEventListener('DOMContentLoaded', () => watch());
  /* At the end of the page, what sits in the lower margin has nowhere left to go. */
  addEventListener('scroll', () => {
    if (innerHeight + scrollY < root.scrollHeight - 2) return;
    waiting.forEach(s => { if (s.getBoundingClientRect().top < innerHeight) show(s); });
  }, { passive: true });
})();
