"""Shared helpers for check_layout.py and make_previews.py (build a page, open it in headless Chrome)."""
import glob, os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))


def find_chrome(explicit=None):
    """Chrome for Playwright: --chrome, $CHROME_PATH, the one HyperFrames downloads, else Playwright's own."""
    for p in (explicit, os.environ.get("CHROME_PATH")):
        if p and os.path.exists(p):
            return p
    hits = sorted(glob.glob(os.path.expanduser("~/.cache/hyperframes/chrome/**/chrome-headless-shell"), recursive=True))
    return hits[-1] if hits else None


def build_project(tid, theme="charcoal", extra=()):
    cmd = [sys.executable, os.path.join(HERE, "build.py"), tid, "--no-render", "--theme", theme] + list(extra)
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL)
    return os.path.join(HERE, ".build", tid, "index.html")


def launch(p, chrome=None):
    exe = find_chrome(chrome)
    return p.chromium.launch(executable_path=exe) if exe else p.chromium.launch()


def open_page(browser, index, scale=1):
    page = browser.new_page(viewport={"width": 1080, "height": 1920}, device_scale_factor=scale)
    page.goto("file://" + index)
    page.wait_for_function("window.__timelines && window.__timelines.main && document.fonts.status === 'loaded'")
    page.wait_for_timeout(300)
    return page
