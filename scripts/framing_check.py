#!/usr/bin/env python3
"""Check a finished edit before anyone sees it: is it smooth, is all the hair in, is the speaker in the middle?

  python framing_check.py out/talk-v01.mp4
  python framing_check.py out/talk-v01.mp4 --side        the speaker sits beside a graphic on purpose
  python framing_check.py source/clip.mp4 --find         where the head is, to set the crop before you build

Smooth: repeated frames must come in an even pattern. 24 a second put into 30 does not, and it stutters.
Hair: at least 4 percent of the frame height stays free above the hair.
Middle: the face sits between 45 and 55 percent of the width.
It finds faces that look at the camera. Look at the frames yourself too.
"""
import argparse
import sys

from _common import die, need_file


def look(path, every=0.25, start=0.0, seconds=None, motion=False):
    """Returns frames a second, width, height, [(second, middle of the face %, top of the hair %, face width %)], frame differences."""
    try:
        import cv2
        import numpy as np
    except ImportError:
        die("opencv-python and numpy are required: pip install \"opencv-python<5\" numpy")
    if not hasattr(cv2, "CascadeClassifier"):   # version 5 of opencv has no face finder inside
        die("this needs opencv 4. Run: \"%s\" -m pip install \"opencv-python<5\"" % sys.executable)
    cap = cv2.VideoCapture(str(path))
    fps, w, h = cap.get(5) or 30, int(cap.get(3)), int(cap.get(4))
    if start:
        cap.set(1, int(start * fps))
    k = 640 / max(w, h)
    face = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
    prev, moved, heads, n, step = None, [], [], 0, max(1, int(fps * every))
    while seconds is None or n < seconds * fps:
        if not cap.grab():
            break
        if not motion and n % step:
            n += 1
            continue
        ok, im = cap.retrieve()
        if not ok:
            break
        g = cv2.cvtColor(cv2.resize(im, None, fx=k, fy=k, interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2GRAY)
        if motion:
            if prev is not None:
                moved.append(float(np.abs(g.astype("int16") - prev).mean()))
            prev = g.astype("int16")
        if n % step == 0:
            H, W = g.shape
            found = face.detectMultiScale(g, 1.1, 9, minSize=(int(min(H, W) * 0.22),) * 2)   # smaller faces are a corner window
            if len(found):
                x, y, fw, fh = [int(v) for v in max(found, key=lambda f: f[2])]
                cx, top = x + fw / 2, None
                # the hair: from the forehead up, until the rows look like the wall beside the head
                col = g[:max(1, y + fh // 4), max(0, int(cx - fw * 0.22)):int(cx + fw * 0.22)].astype("float32")
                wall = np.concatenate([g[:max(1, y), max(0, int(cx - fw * 1.1)):max(1, int(cx - fw * 0.85))].ravel(),
                                       g[:max(1, y), int(cx + fw * 0.85):int(cx + fw * 1.1)].ravel()]).astype("float32")
                if wall.size and wall.std() < 14:
                    row = min(y, col.shape[0] - 1)
                    while row > 0 and (np.abs(col[row] - float(np.median(wall))) > 16).mean() > 0.35:
                        row -= 1
                    top = row / H * 100 if row < y - fh * 0.08 else None
                if top is None:   # busy wall (shelves, a street): work it out from the size of the face
                    top = max(0.0, (y - fh * 0.22) / H * 100)
                heads.append((n / fps, cx / W * 100, top, fw / W * 100))
        n += 1
    return fps, w, h, heads, moved


def crop_for(path, w, h, start=0.0, seconds=None):
    """The crop that puts the head in the middle with clear space above the hair, shot by shot.
    Returns the ffmpeg crop filter and a note, or None and the reason."""
    import statistics as st
    fps, vw, vh, heads, _ = look(path, 0.25, start, seconds)
    if not heads:
        return None, "no face found, so the frame was not centred. Set it by hand with \"look\""
    usual = st.median(q[3] for q in heads)
    heads = [q for q in heads if usual * 0.6 < q[3] < usual * 1.6]
    # a new shot starts where the head jumps: more than 5% of the width from one look to the next, and it stays there
    shots, frm = [[heads[0]]], [0]
    for a, b in zip(heads, heads[1:]):
        if abs(b[1] - st.median(q[1] for q in shots[-1][-3:])) > 5:
            _, _, _, _, d = look(path, 9, start + a[0], b[0] - a[0] + 2 / fps, motion=True)
            frm.append(round(a[0] * fps) + 1 + d.index(max(d)))
            shots.append([])
        shots[-1].append(b)
    spots = []
    for q in shots:
        tops = sorted(v[2] for v in q)
        spots.append((st.median(v[1] for v in q) / 100 * vw, tops[len(tops) // 20] / 100 * vh))
    full = min(vw, vh * w / h)
    cw = min([full] + [2 * min(cx, vw - cx) for cx, _ in spots])
    ch = cw * h / w
    even = lambda v: int(v) // 2 * 2
    xs = [even(min(max(0, cx - cw / 2), vw - cw)) for cx, _ in spots]
    ys = [even(min(max(0.0, top - 0.08 * ch), vh - ch)) for _, top in spots]
    if min((top - y) / ch for (_, top), y in zip(spots, ys)) < 0.04:
        return None, "HAIR: the hair touches the top of this clip. Use another take or a wider original. No edit can bring it back"

    def when(v):
        e = str(v[-1])
        for f, x in list(zip(frm[1:], v))[::-1]:
            e = "if(lt(n,%d),%d,%s)" % (f, x, e)
        return e
    note = "head centred in %d shot%s" % (len(shots), "" if len(shots) == 1 else "s")
    if cw < 0.6 * full:
        note += ". The speaker sits far to one side, so this zooms in %.1f times. A clip framed in the middle looks better" % (full / cw)
    return "crop=%d:%d:'%s':'%s'" % (even(cw), even(ch), when(xs), when(ys)), note


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("video")
    ap.add_argument("--side", action="store_true", help="do not ask for the middle, only for no sideways jumps")
    ap.add_argument("--find", action="store_true", help="print the place of the head and stop")
    ap.add_argument("--every", type=float, default=0.25, help="seconds between checks (default 0.25)")
    a = ap.parse_args()
    need_file(a.video)
    try:
        import numpy as np
    except ImportError:
        die("opencv-python and numpy are required: pip install \"opencv-python<5\" numpy. If the kit's setup made ~/video-styles/.venv, run this with its python.")
    fps, w, h, heads, moved = look(a.video, a.every, motion=not a.find)
    if a.find:
        if not heads:
            die("no face found")
        m = np.median([q[1] for q in heads])
        tops = [q[2] for q in heads if q[2] is not None]
        print("middle of the face: %.1f%% of the width. Highest hair: %s%% from the top." % (m, "%.1f" % min(tops) if tops else "?"))
        return
    bad = []
    # a stutter is one long step between two short ones, again and again. Smooth graphics over slower footage change in runs.
    # a real one shows at every limit. One that shows at a single limit is only noise in a calm picture
    odds = []
    for limit in (0.05, 0.08, 0.12):
        live = [i for i in range(1, len(moved) - 1) if moved[i] >= limit]
        gaps = np.diff(live)
        if len(gaps) > 20:
            odds.append(float(np.mean([(gaps[i] < 6) and gaps[i] > gaps[i - 1] and gaps[i] > gaps[i + 1] for i in range(1, len(gaps) - 1)])))
    if odds:
        print("smooth   %d frames a second, uneven steps %.0f%%" % (round(fps), min(odds) * 100))
        if min(odds) > 0.12:
            bad.append("stutter")
    if not heads:
        print("face     none found that is big enough. Hair and middle were NOT checked: look at the frames yourself")
    cut = [q for q in heads if q[2] is not None and q[2] < 4]
    print("hair     %d of %d speaker frames have less than 4%% free above the hair%s" % (len(cut), len(heads), "" if not cut else ", first at %.1f s" % cut[0][0]))
    if cut:
        bad.append("hair")
    off = [q for q in heads if not 45 <= q[1] <= 55]
    if a.side:
        jump = [q for p, q in zip(heads, heads[1:]) if abs(q[1] - p[1]) > 4 and abs(q[3] - p[3]) < 4]
        print("place    the speaker changes place %d times%s" % (len(jump), "" if not jump else ", at %s s. Right only when the layout changes: look" % ", ".join("%.1f" % q[0] for q in jump)))
    else:
        print("middle   %d of %d speaker frames are off centre%s" % (len(off), len(heads), "" if not off else ", first at %.1f s (%.0f%%)" % (off[0][0], off[0][1])))
        if off:
            bad.append("middle")
    print("PASS" if not bad else "FAIL: " + ", ".join(bad))
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
