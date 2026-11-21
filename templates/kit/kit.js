/* Scene template kit: text fields, timing and motion presets. Every scene uses these and nothing else.
   build.py writes these globals into the page before this file loads:
     window.F       text fields (the defaults from the scene's SPEC block, plus your fields.json)
     window.SPOKEN  the field names in the order you say them
     window.TIMING  start second of a field (used when there is no word list)
     window.W       your word list, in scene time: [{w, t, e}] or null
     window.DUR     scene length in seconds
     window.EYE_Y   height of the speaker's eyes in the 1080x1920 frame (default 710)
   Timing rule: a field starts when its opening word is spoken. With a word list, field N starts on
   word number (words in all earlier SPOKEN fields) of your list. Without one, TIMING says when. */
(function () {
  const tl = gsap.timeline({ paused: true });
  const FPS = 30, LEAD = 2 / FPS;            // graphics land 2 frames before the sound
  const F = window.F || {}, SP = window.SPOKEN || [], TM = window.TIMING || {}, WL = window.W || null;
  const GAP = 0.18;                          // seconds per word when there is no word list
  const words = (s) => String(s == null ? "" : s).trim().split(/\s+/).filter(Boolean);

  // ---------- fields: every [data-f] element gets its text; spoken text is split into .w word spans ----------
  document.querySelectorAll("[data-f]").forEach((el) => {
    const k = el.getAttribute("data-f"); if (F[k] == null) return;
    if (el.hasAttribute("data-static")) { el.textContent = F[k]; return; }
    el.textContent = "";
    words(F[k]).forEach((w) => {       // no space characters: kit.css puts the gap between words (.w + .w)
      const s = document.createElement("span"); s.className = "w"; s.textContent = w; el.appendChild(s);
    });
  });

  // index of the opening word of each spoken field in your word list
  const OFF = {}; let n = 0; SP.forEach((k) => { OFF[k] = n; n += words(F[k]).length; });
  // default start times: explicit TIMING, else right after the previous field
  const START = {}; let prevEnd = 0.25;
  SP.forEach((k) => {
    START[k] = TM[k] != null ? TM[k] : prevEnd;
    prevEnd = START[k] + words(F[k]).length * GAP + 0.04;
  });
  const startOf = (k) => (WL && WL[OFF[k]] ? WL[OFF[k]].t : START[k]);
  const wordT = (k, i) => {
    if (WL && OFF[k] != null) { const w = WL[OFF[k] + i]; if (w) return w.t; }
    return startOf(k) + i * GAP;
  };
  const T = (ref) => {
    if (typeof ref === "number") return ref;
    if (START[ref] == null) throw new Error("not a spoken field: " + ref);
    return startOf(ref);
  };
  const at = (t) => Math.max(0, t);

  // ---------- motion tokens (see README: motion table) ----------
  const D = { word: .24, pill: .34, card: .42, swap: .40, draw: .90, chart: 1.30, tick: .30, exit: .22, ret: .45, flip: .55 };
  const EZ = { word: "back.out(1.7)", pill: "back.out(1.6)", card: "back.out(1.3)", settle: "power3.out", draw: "power2.inOut", exit: "power2.in" };

  const K = {
    tl, T, LEAD, D, EZ, F,
    startOf, wordT, words,
    // say: animate every word of a field on its own cue. fx = "pop" | "rise" | "flip" | "fade"
    say(field, fx = "pop", dy = 14) {
      const el = document.querySelector(`[data-f="${field}"]`); if (!el) throw new Error("no element for field " + field);
      el.querySelectorAll(".w").forEach((w, i) => {
        const t = at(wordT(field, i) - LEAD);
        if (fx === "rise") tl.fromTo(w, { opacity: 0, y: dy, filter: "blur(10px)" }, { opacity: 1, y: 0, filter: "blur(0px)", duration: D.card, ease: EZ.settle }, t);
        else if (fx === "flip") tl.fromTo(w, { opacity: 0, rotationX: -98, transformPerspective: 1400, transformOrigin: "50% 60%" }, { opacity: 1, rotationX: 0, duration: D.flip, ease: "back.out(1.4)" }, t);
        else if (fx === "fade") tl.fromTo(w, { opacity: 0 }, { opacity: 1, duration: .3, ease: "power1.out" }, t);
        else tl.fromTo(w, { opacity: 0, y: dy, scale: .9 }, { opacity: 1, y: 0, scale: 1, duration: D.word, ease: EZ.word }, t);
      });
    },
    // a caption pill swings in under its line
    pill(el, ref) { tl.fromTo(el, { opacity: 0, x: 70, rotation: -9 }, { opacity: 1, x: 0, rotation: -3, duration: D.pill, ease: EZ.pill }, at(T(ref) - LEAD - .06)); },
    // a scene pill or chip slides in from a side
    chip(el, ref, from = 90) { tl.fromTo(el, { opacity: 0, x: from, scale: .86 }, { opacity: 1, x: 0, scale: 1, duration: .36, ease: "back.out(1.5)" }, at(T(ref) - LEAD - .1)); },
    // a white card or document rises into place
    card(el, ref, dy = 140) { tl.fromTo(el, { opacity: 0, y: dy, scale: .94 }, { opacity: 1, y: 0, scale: 1, duration: D.card, ease: EZ.card }, at(T(ref) - LEAD - .12)); },
    // a stroke draws itself (underline, connector, chart line)
    draw(el, ref, dur = D.draw, ease = EZ.draw) {
      const p = typeof el === "string" ? document.querySelector(el) : el; const L = p.getTotalLength ? p.getTotalLength() : 1000;
      tl.set(p, { strokeDasharray: L, strokeDashoffset: L, opacity: 0 }, 0);
      tl.set(p, { opacity: 1 }, at(T(ref) - LEAD));
      tl.to(p, { strokeDashoffset: 0, duration: dur, ease }, at(T(ref) - LEAD));
    },
    // a tick or dot pops (one spring)
    tick(el, ref) { tl.fromTo(el, { opacity: 0, scale: 0 }, { opacity: 1, scale: 1, duration: D.tick, ease: "back.out(2.2)" }, at(T(ref) - LEAD)); },
    fade(el, ref, d = .3) { tl.fromTo(el, { opacity: 0 }, { opacity: 1, duration: d, ease: "power1.out" }, at(T(ref) - LEAD)); },
    show(el, ref) { tl.set(el, { opacity: 1 }, at(T(ref))); },
    hide(el, ref) { tl.set(el, { opacity: 0 }, at(T(ref))); },
    // count a number up on its cue; fmt(v) returns the text
    count(el, ref, from, to, dur, fmt) {
      const node = typeof el === "string" ? document.querySelector(el) : el; const o = { v: from };
      const f = () => { node.textContent = fmt(o.v); };
      tl.call(f, null, 0);
      tl.to(o, { v: to, duration: dur, ease: "power2.out", onUpdate: f }, at(T(ref) - LEAD));
      tl.call(() => { o.v = to; f(); }, null, at(T(ref) - LEAD + dur + .01));
    },
    // ---------- camera: scale s with the speaker's eyes kept at (540, ey) ----------
    CAM: "#cam",
    camAt(s, ey) { const E = window.EYE_Y || 710; return { x: 540 - s * 540, y: ey - s * E, scale: s }; },
    cam(t, s, ey, dur = 0, ease = "power2.out") {
      if (dur <= 0) tl.set(K.CAM, K.camAt(s, ey), at(T(t)));
      else tl.to(K.CAM, { ...K.camAt(s, ey), duration: dur, ease }, at(T(t)));
    },
    // hard cut back to the speaker with a blur and zoom that clears
    blurReturn(t, s, ey) {
      t = at(T(t));
      tl.set(K.CAM, { ...K.camAt(s * 1.12, ey), filter: "blur(36px) brightness(1.12)" }, t);
      tl.to(K.CAM, { ...K.camAt(s, ey), filter: "blur(0px) brightness(1)", duration: D.ret, ease: EZ.settle }, t);
    },
    // a full-screen scene is a hard cut on the spoken word: visible from ref to ref2
    scene(el, ref, ref2) { tl.set(el, { opacity: 0 }, 0); tl.set(el, { opacity: 1 }, at(T(ref) - LEAD)); if (ref2 != null) tl.set(el, { opacity: 0 }, at(T(ref2) - LEAD)); },
    // the background of a scene never holds still
    drift(sel, ref) {
      const t = at(T(ref) - LEAD), d = Math.max(.5, window.DUR - t);
      tl.fromTo(sel + " .glow", { scale: .9 }, { scale: 1.08, duration: d, ease: "none" }, t);
      tl.fromTo(sel + " .dots", { y: 0 }, { y: -40, duration: d, ease: "none" }, t);
    },
    // fit an underline svg under the words of a field. Call before any K.say.
    under(svgSel, fieldSel, dy = 4, grow = 0) {
      const el = document.querySelector(fieldSel), svg = document.querySelector(svgSel);
      const r = document.createRange(); r.selectNodeContents(el); const b = r.getBoundingClientRect();
      const par = svg.offsetParent ? svg.offsetParent.getBoundingClientRect() : { left: 0, top: 0 };
      const w = Math.round(b.width + 2 * grow);
      svg.style.left = (b.left - par.left - grow) + "px"; svg.style.width = w + "px"; svg.style.top = (b.bottom - par.top + dy) + "px";
      svg.setAttribute("viewBox", `0 0 ${w} 44`);
      svg.querySelector("path").setAttribute("d", `M8 30 C ${w * .26} 14, ${w * .62} 10, ${w - 8} 22`);
    },
    done() {
      tl.set({}, {}, window.DUR);
      window.__timelines = window.__timelines || {}; window.__timelines["main"] = tl;
    },
  };
  window.K = K;
})();
