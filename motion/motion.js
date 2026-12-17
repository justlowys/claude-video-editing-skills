/* Motion code shared by every style. Times are seconds. Each helper starts on a spoken word.
   Everything goes on one paused GSAP timeline, so a render is the same every time.
   Rules: no Math.random, no Date, no CSS animations, no setTimeout. */
const tl = gsap.timeline({ paused: true });
const ROOT = document.getElementById('root'), DUR = +ROOT.dataset.duration, W = +ROOT.dataset.width, H = +ROOT.dataset.height;
const all = (s) => [...document.querySelectorAll(s)];
const EARLY = 2 / 30;                               // words and graphics land 2 frames before the sound
const M = {
  // a page that is on screen from a to b. Hard cut in, hard cut out
  cut(s, a, b = DUR + 1) { if (a > 0) tl.set(s, { autoAlpha: 0 }, 0); tl.set(s, { autoAlpha: 1 }, a); if (b < DUR) tl.set(s, { autoAlpha: 0 }, b); },
  // the camera opens close and pulls back fast, then drifts until the cut. origin is the point it looks at
  open(s, a, b, o = {}) { const d = o.d ?? 0.85; tl.set(s, { transformOrigin: o.origin ?? '50% 50%' }, 0);
    tl.fromTo(s, { scale: o.from ?? 2.2 }, { scale: 1, duration: d, ease: 'expo.out', immediateRender: false }, a);
    tl.to(s, { scale: o.drift ?? 0.95, duration: Math.max(0.05, b - a - d), ease: 'none' }, a + d); },
  // slow push on the speaker or on a picture
  push(s, a, b, from = 1, to = 1.03, origin = '50% 25%') { tl.set(s, { transformOrigin: origin }, 0); tl.fromTo(s, { scale: from }, { scale: to, duration: b - a - 0.001, ease: 'none', immediateRender: a === 0 }, a); },
  // zoom a page so that its point (x, y) sits in the middle of the frame
  look(s, t, d, x, y, z, ease = 'power3.inOut') { tl.set(s, { transformOrigin: '0 0' }, 0); tl.to(s, { x: W / 2 - x * z, y: H / 2 - y * z, scale: z, duration: d, ease }, t); },
  // each word fades up as it is said. The next word is already faint. Put each word in an <i>
  words(s, times) { all(s + ' i').forEach((e, n) => tl.fromTo(e, { opacity: 0, filter: 'blur(9px)', y: 15 }, { opacity: 1, filter: 'blur(0px)', y: 0, duration: 0.24, ease: 'power2.out' }, Math.max(0, times[n] - 0.1))); },
  // things arrive one after another. from = {x, y, scale}
  arrive(s, t, o = {}) { tl.fromTo(s, { opacity: 0, x: o.x ?? 0, y: o.y ?? 0, scale: o.scale ?? 1 }, { opacity: 1, x: 0, y: 0, scale: 1, duration: o.d ?? 0.45, ease: o.ease ?? 'power3.out', stagger: o.gap ?? 0.13 }, Math.max(0, t - EARLY)); },
  // a small blob grows into a pill or a card
  pill(s, t, width, d = 0.55) { tl.set(s, { opacity: 0 }, 0); tl.set(s, { opacity: 1 }, t - EARLY); tl.fromTo(s, { width: width * 0.16, scale: 0.5 }, { width, scale: 1, duration: d, ease: 'power3.out' }, t - EARLY); },
  // a thin line grows into a box, then its <span> wipes in
  grow(s, t, d = 0.26) { all(s + ' span').forEach((e) => { if (getComputedStyle(e).display === 'inline') e.style.display = 'inline-block'; }); // a plain span hides its second line
    tl.set(s, { opacity: 0 }, 0); tl.set(s, { opacity: 1 }, t); tl.fromTo(s, { clipPath: 'inset(22% 98% 22% 0%)' }, { clipPath: 'inset(0% 0% 0% 0%)', duration: d, ease: 'power3.out' }, t);
    if (all(s + ' span').length) tl.fromTo(s + ' span', { clipPath: 'inset(0 100% 0 0)' }, { clipPath: 'inset(0 0% 0 0)', duration: 0.3, ease: 'none' }, t + 0.08); },
  // text appears left to right, like handwriting
  write(s, t, d = 0.5) { tl.fromTo(s, { clipPath: 'inset(-20% 102% -20% -5%)' }, { clipPath: 'inset(-20% -5% -20% -5%)', duration: d, ease: 'none' }, Math.max(0, t - EARLY)); },
  // an SVG line or circle draws itself
  draw(s, t, d = 0.5) { all(s).forEach((p) => { p.setAttribute('pathLength', 1); p.style.strokeDasharray = '1 1'; }); tl.set(s, { opacity: 0 }, 0); tl.set(s, { opacity: 1 }, t); tl.fromTo(s, { strokeDashoffset: 1 }, { strokeDashoffset: 0, duration: d, ease: 'power2.inOut' }, t); },
  // items trade places: the list turns round. step = distance between two items, arc = how far they swing
  flip(s, t, step, o = {}) { const L = all(s), mid = (L.length - 1) / 2, ax = o.axis ?? 'x', other = ax === 'x' ? 'y' : 'x';
    L.forEach((e, i) => { const arc = i < mid ? -(o.arc ?? 90) : i > mid ? (o.arc ?? 90) : 0; tl.to(e, { [ax]: (2 * mid - 2 * i) * step, duration: 0.5, ease: 'power3.inOut' }, t); tl.to(e, { keyframes: { [other]: [0, arc, 0] }, duration: 0.5, ease: 'power1.inOut' }, t); }); },
  // pick one: it grows, the others step back and fade
  pick(s, n, t, o = {}) { all(s).forEach((e, i) => tl.to(e, i === n ? { scale: o.grow ?? 1.2, duration: 0.42, ease: 'back.out(1.6)' } : { scale: 0.84, opacity: 0.28, [o.axis ?? 'x']: (i < n ? -1 : 1) * (o.away ?? 70), duration: 0.36, ease: 'power3.inOut' }, t)); },
  // a number counts up to the real figure
  count(s, t, to, o = {}) { const n = Math.round((o.d ?? 0.8) * 30), f = (v) => (o.before ?? '') + Math.round(v).toLocaleString('en-US') + (o.after ?? ''); tl.set(s, { textContent: f(o.from ?? 0) }, 0); for (let i = 1; i <= n; i++) { const u = 1 - Math.pow(1 - i / n, 3); tl.set(s, { textContent: f((o.from ?? 0) + (to - (o.from ?? 0)) * u) }, t + i / 30); } },
  // the mouse goes to (x, y) and clicks at time t
  click(s, t, x0, y0, x, y, d = 0.4) { tl.set(s, { opacity: 0 }, 0); tl.set(s, { opacity: 1 }, t - d - 0.04); tl.fromTo(s, { x: x0, y: y0 }, { x, y, duration: d, ease: 'power2.inOut' }, t - d - 0.04); tl.to(s, { scale: 0.82, duration: 0.06, yoyo: true, repeat: 1 }, t); },
  // big to size in a few frames
  slam(s, t, from = 1.5, d = 0.13) { tl.set(s, { opacity: 0 }, 0); tl.set(s, { opacity: 1 }, t - EARLY); tl.fromTo(s, { scale: from }, { scale: 1, duration: d, ease: 'power4.out', immediateRender: false }, t - EARLY); },
  // a short shake that dies out
  knock(s, t, n = 18) { [[-n, n * 0.5], [n * 0.7, -n * 0.4], [-n * 0.4, n * 0.2], [0, 0]].forEach(([x, y], i) => tl.set(s, { x, y }, t + i / 24)); },
  // a clip that keeps playing inside a frame. The picture is a strip of 24 frames (6 across, 4 down) from render_edit.py --strip
  live(s, a, b) { all(s).forEach((e) => { e.style.backgroundSize = '600% 400%'; e.style.backgroundImage = `url(assets/${e.dataset.strip})`; for (let i = 0; a + i / 12 < b; i++) { const f = i % 24; tl.set(e, { backgroundPosition: `${(f % 6) * 20}% ${Math.floor(f / 6) * 100 / 3}%` }, a + i / 12); } }); },
  // call once, at the end
  done() { tl.set({}, {}, DUR); window.__timelines = window.__timelines || {}; window.__timelines.main = tl; },
};
