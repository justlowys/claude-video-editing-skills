#!/usr/bin/env python3
"""Layout gate. Plays each scene's live page every 0.1 s and checks:
  - all text inside y 220-1470 and x 30-1050
  - the right 140 px clear below y 1100 (social app buttons)
  - Title Case on screen
  - caption pills never sit over the letters of their line
  - no text on the speaker's face or hair while the footage shows
Usage: python check_layout.py            (all 20, default theme)
       python check_layout.py T03 T09 --theme light
Needs: pip install playwright  (and either `playwright install chromium` or a Chrome path in --chrome / $CHROME_PATH)"""
import argparse, re, sys
from playwright.sync_api import sync_playwright
from _common import build_project, launch, open_page

JS = r"""
(t) => {
  const tl = window.__timelines.main; tl.totalTime(t, false);
  const eff = (el) => { let o = 1; for (let e = el; e && e !== document.body; e = e.parentElement) { const cs = getComputedStyle(e); o *= +cs.opacity; if (cs.display === 'none' || cs.visibility === 'hidden') return 0; } return o; };
  const R = (el) => { const r = el.getBoundingClientRect(); return [r.left, r.top, r.right, r.bottom]; };
  let covered = false;
  for (const s of document.querySelectorAll('.scene, #sc, #br')) if (eff(s) > .5) covered = true;
  const camF = getComputedStyle(document.querySelector('#cam')).filter; if (/blur\((\d+)/.test(camF) && +RegExp.$1 > 6) covered = true;
  // camera -> face box (full frame: x 375-705, hair top 480, chin 955 when the eyes sit at y 710)
  const E = window.EYE_Y || 710, dy = E - 710;
  const m = new DOMMatrix(getComputedStyle(document.querySelector('#cam')).transform);
  const s = m.a, face = [m.e + 375 * s, m.f + (480 + dy) * s, m.e + 705 * s, m.f + (955 + dy) * s + 40];
  const words = [];
  for (const el of document.querySelectorAll('#root *')) {
    if (el.closest('svg') || el.tagName === 'SCRIPT' || el.tagName === 'STYLE') continue;
    const nodes = [...el.childNodes].filter(n => n.nodeType === 3 && n.textContent.trim());
    const own = nodes.map(n => n.textContent.trim()).join(' ');
    if (!own) continue;
    const o = eff(el); if (o < .5) continue;
    const rg = document.createRange(); rg.setStartBefore(nodes[0]); rg.setEndAfter(nodes[nodes.length - 1]);   // the text itself, not its box
    const rr = rg.getBoundingClientRect();
    words.push({ txt: own, r: [rr.left, rr.top, rr.right, rr.bottom], cap: !!el.closest('.cap'), pill: !!el.closest('.cpill'), giant: !!el.closest('#giant'), hub: !!el.closest('#hub') });
  }
  const pills = [...document.querySelectorAll('.cpill')].filter(p => eff(p) > .5).map(p => ({ r: R(p) }));
  return { covered, face, words, pills };
}
"""


def ov(a, b, pad=0):
    return a[0] < b[2] - pad and b[0] < a[2] - pad and a[1] < b[3] - pad and b[1] < a[3] - pad


def check(page):
    dur = page.evaluate("window.DUR")
    issues, t = {}, 0.0
    while t < dur:
        d = page.evaluate(JS, t)
        for w in d["words"]:
            x0, y0, x1, y1 = w["r"]
            k = None
            if y0 < 218 or y1 > 1472:
                k = f"outside y 220-1470: '{w['txt']}' y {y0:.0f}-{y1:.0f}"
            elif x0 < 30 or x1 > 1050:
                k = f"outside x 30-1050: '{w['txt']}' x {x0:.0f}-{x1:.0f}"
            elif x1 > 942 and y1 > 1100:
                k = f"right zone: '{w['txt']}' x1 {x1:.0f} y1 {y1:.0f}"
            elif re.search(r"(^|\s)[a-z]", w["txt"]):
                k = f"not Title Case: '{w['txt']}'"
            elif not d["covered"] and not w["giant"] and not w["hub"] and ov(w["r"], d["face"]):
                k = f"on face or hair: '{w['txt']}'"
            if k:
                issues.setdefault(k, round(t, 1))
        for p in d["pills"]:
            for w in d["words"]:
                if w["pill"] or not w["cap"]:
                    continue
                if ov(p["r"], w["r"], pad=4):
                    x0, y0, x1, y1 = w["r"]
                    h = y1 - y0
                    if ov(p["r"], [x0, y0 + .15 * h, x1, y1 - .2 * h]):
                        issues.setdefault(f"pill over letters of '{w['txt']}'", round(t, 1))
        t += .1
    return issues


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("ids", nargs="*")
    ap.add_argument("--theme", default="charcoal")
    ap.add_argument("--chrome")
    a = ap.parse_args()
    ids = [i.upper() for i in a.ids] or [f"T{n:02d}" for n in range(1, 21)]
    bad = 0
    with sync_playwright() as p:
        b = launch(p, a.chrome)
        for tid in ids:
            page = open_page(b, build_project(tid, a.theme))
            iss = check(page)
            page.close()
            print(tid, "OK" if not iss else "FAIL")
            for k, v in iss.items():
                print(f"   t={v}: {k}")
            bad += bool(iss)
        b.close()
    print(f"\n{len(ids) - bad} of {len(ids)} pass")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
