// Progressive-enhancement sticky <canvas> scroll-film player.
// Requires GSAP + ScrollTrigger registered on window before invocation.
export function scrollFilm(root) {
  if (!root || typeof ScrollTrigger === 'undefined') return;

  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const conn = navigator.connection;
  const slow = Boolean(conn && (conn.saveData || /2g/.test(conn.effectiveType || '')));
  if (reduce || slow) return; // Keep static fallback visible

  const mobile = matchMedia('(max-width: 768px)').matches;
  const sets = JSON.parse(root.dataset.frames);
  const set = sets[mobile ? 'mobile' : 'desktop'] || sets.desktop;
  const stops = JSON.parse(root.dataset.stops);

  const staticEl = root.querySelector('.film-static');
  const live = root.querySelector('.film-live');
  if (!live || !set || !Array.isArray(stops) || stops.length === 0) return;

  if (staticEl) staticEl.hidden = true;
  live.hidden = false;

  const canvas = live.querySelector('canvas');
  const ctx = canvas.getContext('2d');
  const poster = live.querySelector('.film-poster');
  const sections = [...live.querySelectorAll('[data-stop]')];

  const base = set.base.endsWith('/') ? set.base : `${set.base}/`;
  const url = (i) => `${base}${String(i + 1).padStart(4, '0')}.webp`;
  const last = Math.max(0, set.count - 1);
  const frameOf = (t) => Math.min(last, Math.max(0, Math.round(t * set.fps)));

  if (poster) poster.src = url(0);

  // Build normalized scroll timeline tuned for 4-6 beats / 15-30s videos:
  // Each beat gets a hold zone (0.6 screens) for its overlaid title & description,
  // followed by a play zone proportional to clip duration between stops.
  const HOLD = 0.6;
  const PER_SEC = 0.55;
  const pieces = [];
  let len = 0;

  stops.forEach((t, i) => {
    const f = frameOf(t);
    pieces.push({ a: len, b: len + HOLD, f0: f, f1: f, stop: i });
    len += HOLD;
    if (i < stops.length - 1) {
      const play = Math.max(0.85, (stops[i + 1] - t) * PER_SEC);
      pieces.push({ a: len, b: len + play, f0: f, f1: frameOf(stops[i + 1]), stop: -1 });
      len += play;
    }
  });

  pieces.forEach((p) => {
    p.a /= len;
    p.b /= len;
  });

  live.style.height = `${len * (mobile ? 68 : 95) + 100}vh`;

  const imgs = new Array(set.count);
  let target = 0;
  let shown = 0;
  let drawn = null;
  let ticking = false;

  function size() {
    const dpr = Math.min(2, devicePixelRatio || 1);
    canvas.width = Math.max(1, Math.round(canvas.clientWidth * dpr));
    canvas.height = Math.max(1, Math.round(canvas.clientHeight * dpr));
    drawn = null;
    paint(Math.round(shown));
  }

  function nearest(i) {
    for (let d = 0; d <= last; d++) {
      if (i - d >= 0 && imgs[i - d] && imgs[i - d].naturalWidth) return imgs[i - d];
      if (i + d <= last && imgs[i + d] && imgs[i + d].naturalWidth) return imgs[i + d];
    }
    return null;
  }

  function paint(i) {
    const img = nearest(i);
    if (!img || img === drawn) return;
    const scale = Math.max(canvas.width / img.naturalWidth, canvas.height / img.naturalHeight);
    const w = img.naturalWidth * scale;
    const h = img.naturalHeight * scale;
    ctx.drawImage(img, (canvas.width - w) / 2, (canvas.height - h) / 2, w, h);
    drawn = img;
    if (poster) poster.style.opacity = '0';
  }

  // Smooth frame-chasing loop so rapid trackpad flicks step frame-by-frame instead of jumping.
  function tick() {
    const d = target - shown;
    shown =
      Math.abs(d) < 0.5
        ? target
        : shown + Math.sign(d) * Math.min(Math.abs(d), Math.max(1, Math.abs(d) * 0.2));
    paint(Math.round(shown));
    ticking = shown !== target;
    if (ticking) requestAnimationFrame(tick);
  }

  function render() {
    if (!ticking) {
      ticking = true;
      requestAnimationFrame(tick);
    }
  }

  // Preload sequentially across the first beat span first, then radially outward from current target.
  const firstSpan = stops.length > 1 ? frameOf(stops[1]) : last;
  let head = 0;
  let busy = 0;

  function pick() {
    if (head <= firstSpan) return head++;
    for (let d = 0; d <= last; d++) {
      if (target + d <= last && !imgs[target + d]) return target + d;
      if (target - d >= 0 && !imgs[target - d]) return target - d;
    }
    return -1;
  }

  function next() {
    while (busy < 8) {
      const i = pick();
      if (i < 0) return;
      if (imgs[i]) continue;
      busy++;
      const im = new Image();
      im.decoding = 'async';
      im.onload = im.onerror = () => {
        busy--;
        if (Math.abs(i - Math.round(shown)) <= 2) {
          drawn = null;
          render();
        }
        next();
      };
      im.src = url(i);
      imgs[i] = im;
    }
  }

  imgs[0] = new Image();
  imgs[0].onload = size;
  imgs[0].src = url(0);

  const startPreload = () => next();
  if (document.readyState === 'complete') {
    startPreload();
  } else {
    addEventListener('load', startPreload, { once: true });
  }

  ScrollTrigger.create({
    trigger: live,
    start: 'top top',
    end: 'bottom bottom',
    onUpdate(st) {
      const p = st.progress;
      const piece = pieces.find((x) => p <= x.b) || pieces[pieces.length - 1];
      const r = (p - piece.a) / Math.max(1e-6, piece.b - piece.a);
      target = Math.round(piece.f0 + (piece.f1 - piece.f0) * Math.min(1, Math.max(0, r)));
      sections.forEach((el) => el.classList.toggle('is-on', Number(el.dataset.stop) === piece.stop));
      render();
      next();
    },
  });

  addEventListener('resize', size);
}
