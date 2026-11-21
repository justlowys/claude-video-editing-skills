#!/usr/bin/env python3
"""Check on-screen text in an HTML video page, frame by frame (Playwright + Chromium).

Example: python layout_check.py path/to/index.html --duration 12 --step 0.1 --face-box 375,480,330,475

The page is loaded at 1080x1920 (change with --width/--height). The script steps the
page timeline and checks every visible text element at each step. Timeline hook, first
found wins:
  1. window.__timelines.main  (HyperFrames: a registry of GSAP timelines; any value is used if there is no "main")
  2. window.__timeline        (a single GSAP timeline)
  3. gsap.globalTimeline
The timeline is paused and seeked with totalTime(t, false). Duration comes from --duration,
else window.DUR, else the timeline duration.
Checks (a text element counts as visible when its opacity chain is >= --min-opacity):
  y         text box inside y 220-1470 (--safe-top / --safe-bottom)
  right     nothing in the right 140 px below y 1100 (--right-zone / --right-from)
  case      Title Case (small words like of, the, and allowed in the middle; --no-title-case to skip)
  frame     text box fully inside the frame
  face      overlap with --face-box x,y,w,h in frame pixels
Prints each failure once, with the first time it appears and its selector. Exit code 1 on failure.
"""
import argparse
import re
import sys

from _common import die, need_file

MINOR = {"a", "an", "the", "and", "or", "but", "nor", "for", "of", "in", "on", "at", "to", "by", "vs", "via", "as", "per"}

JS_SEEK = r"""
(t) => {
  let tl = null;
  if (window.__timelines) tl = window.__timelines.main || Object.values(window.__timelines)[0];
  if (!tl && window.__timeline) tl = window.__timeline;
  if (!tl && window.gsap) tl = window.gsap.globalTimeline;
  if (!tl) return false;
  tl.pause();
  tl.totalTime(t, false);
  return true;
}
"""

JS_DURATION = r"""
() => {
  if (typeof window.DUR === 'number') return window.DUR;
  let tl = null;
  if (window.__timelines) tl = window.__timelines.main || Object.values(window.__timelines)[0];
  if (!tl && window.__timeline) tl = window.__timeline;
  if (!tl && window.gsap) tl = window.gsap.globalTimeline;
  return tl ? tl.duration() : null;
}
"""

JS_TEXT = r"""
(minOp) => {
  const eff = (el) => {
    let o = 1;
    for (let e = el; e && e.nodeType === 1; e = e.parentElement) {
      const cs = getComputedStyle(e);
      if (cs.display === 'none' || cs.visibility === 'hidden') return 0;
      o *= parseFloat(cs.opacity);
    }
    return o;
  };
  const sel = (el) => {
    const parts = [];
    for (let e = el; e && e.nodeType === 1 && e !== document.documentElement; e = e.parentElement) {
      let s = e.tagName.toLowerCase();
      if (e.id) { parts.unshift(s + '#' + e.id); break; }
      const cls = (e.getAttribute('class') || '').trim().split(/\s+/).filter(Boolean).slice(0, 2);
      if (cls.length) s += '.' + cls.join('.');
      parts.unshift(s);
      if (parts.length >= 3) break;
    }
    return parts.join(' > ');
  };
  const out = [];
  const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_ELEMENT);
  for (let el = walker.currentNode; el; el = walker.nextNode()) {
    const tag = el.tagName;
    if (!tag || ['SCRIPT', 'STYLE', 'NOSCRIPT', 'TITLE', 'HEAD'].includes(tag)) continue;
    const nodes = [...el.childNodes].filter(n => n.nodeType === 3 && n.textContent.trim());
    if (!nodes.length) continue;
    const o = eff(el);
    if (o < minOp) continue;
    let l = 1e9, tp = 1e9, r = -1e9, b = -1e9;
    for (const n of nodes) {
      const rg = document.createRange();
      rg.selectNodeContents(n);
      for (const q of rg.getClientRects()) {
        if (q.width < 0.5 || q.height < 0.5) continue;
        l = Math.min(l, q.left); tp = Math.min(tp, q.top); r = Math.max(r, q.right); b = Math.max(b, q.bottom);
      }
    }
    if (l > r) continue;
    out.push({ sel: sel(el), text: nodes.map(n => n.textContent.trim()).join(' '), box: [l, tp, r, b], op: o });
  }
  return out;
}
"""


def title_case_problem(text):
    words = [w for w in re.split(r"\s+", text) if w]
    for k, w in enumerate(words):
        core = re.sub(r"^[^A-Za-z0-9]+", "", w)
        if not core or not core[0].isalpha():
            continue
        if core[0].isupper():
            continue
        if core.lower().strip(".,!?:;") in MINOR and 0 < k < len(words) - 1:
            continue
        return w
    return None


def overlap(a, b):
    return a[0] < b[2] and b[0] < a[2] and a[1] < b[3] and b[1] < a[3]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("html")
    ap.add_argument("--duration", type=float, default=None, help="seconds to scan (default: window.DUR or timeline duration)")
    ap.add_argument("--step", type=float, default=0.1, help="seconds between checks (default 0.1)")
    ap.add_argument("--width", type=int, default=1080)
    ap.add_argument("--height", type=int, default=1920)
    ap.add_argument("--safe-top", type=float, default=220)
    ap.add_argument("--safe-bottom", type=float, default=1470)
    ap.add_argument("--right-zone", type=float, default=140, help="width of the keep-clear strip on the right (default 140)")
    ap.add_argument("--right-from", type=float, default=1100, help="strip applies below this y (default 1100)")
    ap.add_argument("--min-opacity", type=float, default=0.5, help="ignore text fainter than this (default 0.5)")
    ap.add_argument("--face-box", default=None, help="x,y,w,h of a face in frame pixels")
    ap.add_argument("--no-title-case", action="store_true", help="skip the Title Case check")
    ap.add_argument("--tol", type=float, default=2, help="pixel tolerance (default 2)")
    a = ap.parse_args()
    need_file(a.html)
    face = None
    if a.face_box:
        try:
            x, y, w, h = [float(v) for v in a.face_box.split(",")]
        except ValueError:
            die("--face-box must be x,y,w,h")
        face = [x, y, x + w, y + h]
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        die("playwright is not installed. Run: pip install playwright && playwright install chromium")
    import os
    url = "file://" + os.path.abspath(a.html)
    fails = {}
    with sync_playwright() as p:
        try:
            browser = p.chromium.launch()
        except Exception as e:
            die(f"could not start Chromium ({str(e).splitlines()[0]}). Run: playwright install chromium")
        page = browser.new_page(viewport={"width": a.width, "height": a.height})
        page.goto(url)
        try:
            page.wait_for_function("document.fonts.status === 'loaded'", timeout=10000)
        except Exception:
            pass
        page.wait_for_timeout(300)
        dur = a.duration if a.duration is not None else page.evaluate(JS_DURATION)
        if not dur:
            print("warning: no timeline found and no --duration; checking time 0 only", file=sys.stderr)
            dur = 0
        steps = int(round(dur / a.step)) if dur else 0
        for k in range(steps + 1 if dur else 1):
            t = round(k * a.step, 3)
            if dur and t > dur:
                break
            page.evaluate(JS_SEEK, t)
            for e in page.evaluate(JS_TEXT, a.min_opacity):
                l, tp, r, b = e["box"]
                txt, sel = e["text"], e["sel"]
                found = []
                if tp < a.safe_top - a.tol or b > a.safe_bottom + a.tol:
                    found.append(("y", f"outside y {a.safe_top:.0f}-{a.safe_bottom:.0f}: y {tp:.0f}-{b:.0f}"))
                if r > a.width - a.right_zone + a.tol and b > a.right_from:
                    found.append(("right", f"in right {a.right_zone:.0f}px zone below y {a.right_from:.0f}: x1 {r:.0f}, y1 {b:.0f}"))
                if l < -a.tol or r > a.width + a.tol or tp < -a.tol or b > a.height + a.tol:
                    found.append(("frame", f"overflows the frame: box {[round(v) for v in e['box']]}"))
                if not a.no_title_case:
                    bad = title_case_problem(txt)
                    if bad:
                        found.append(("case", f"not Title Case at '{bad}'"))
                if face and overlap(e["box"], face):
                    found.append(("face", f"over face box {[round(v) for v in face]}"))
                for rule, msg in found:
                    key = (rule, sel, txt)
                    rec = fails.setdefault(key, {"first": t, "last": t, "msg": msg})
                    rec["last"] = t
        browser.close()
    if not fails:
        print(f"PASS: all visible text clean over {dur:.1f}s at {a.step}s steps")
        return 0
    for (rule, sel, txt), r in sorted(fails.items(), key=lambda kv: kv[1]["first"]):
        print(f"FAIL t={r['first']:.1f}-{r['last']:.1f}s [{rule}] {sel} '{txt[:50]}': {r['msg']}")
    print(f"{len(fails)} failure(s)")
    return 1


if __name__ == "__main__":
    sys.exit(main())
