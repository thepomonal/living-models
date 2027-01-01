"""Exercise the released files and two independent builds in offline Chromium."""
import argparse
from pathlib import Path
import os
import subprocess
import sys
from tempfile import TemporaryDirectory
from playwright.sync_api import sync_playwright, expect

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "production"))
from build import pinned, reference, project, render


def check(browser, path, width, height, reduced):
    print(path.name, width, height, reduced, flush=True)
    page = browser.new_page(viewport=dict(width=width, height=height), offline=True,
                            has_touch=True, reduced_motion="reduce" if reduced else "no-preference")
    page.set_default_timeout(3500)
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.on("request", lambda r: errors.append(r.url[:100]) if r.url != path.as_uri()
            and not r.url.startswith(("data:", "blob:")) else None)
    page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
    page.add_init_script("""window.starts=0;
      window.AudioContext = class extends AudioContext {constructor(...args){super(...args);starts++}};
      window.webkitAudioContext=window.AudioContext;
      const play=HTMLMediaElement.prototype.play;
      HTMLMediaElement.prototype.play=function(){starts++;return play.call(this)};""")
    page.goto(path.as_uri())
    page.wait_for_timeout(180)
    assert not errors, errors
    assert not page.locator('input[type="range"],[role="slider"]:not(svg #wheel[aria-label^="Crankshaft angle"])').count()
    assert not page.get_by_text("TODO", exact=True).count()
    loc = page.locator
    info, deck = loc("#info"), loc("#deck")
    expect(deck).to_be_hidden()
    expect(info).to_have_css("color", "rgb(255, 208, 138)")
    expect(loc("#editorial")).to_have_css("pointer-events", "none")
    box = info.bounding_box()
    assert box["width"] == box["height"] == 48 and box["x"] == width-64 and box["y"] == height-64, box
    title = loc("#editorial h1").bounding_box()
    assert title["x"] < 50 and title["y"] > height*.6 and title["x"]+title["width"] < box["x"], title
    assert "Arial" in loc("#editorial h1").evaluate("e=>getComputedStyle(e).fontFamily")
    etude = bool(loc("#field").count())
    diesel = bool(loc("#hotspots").count())
    if etude:
        expect(loc("#editorial h1")).to_have_css("font-weight", "300")
        if reduced:
            expect(loc("#editorial")).to_have_css("transition-duration", "0s")
        field = loc("#field")
        before = field.evaluate("e=>e.toDataURL()")
        page.touchscreen.tap(100, 130)
        expect(loc("#editorial")).to_have_class("receded")
        field.press("Space")
        assert before != field.evaluate("e=>e.toDataURL()")
        for key in "1234r":
            field.press(key)
        expect(loc("#live")).to_have_text("Culture reseeded")
    elif not diesel:
        loc("#wheel circle").first.press("Enter")
        expect(loc("#unitTitle")).to_have_text("Hub")
        page.keyboard.press("Escape")
    else:
        crank = loc("#wheel")
        initial = crank.get_attribute("aria-valuenow")
        crank.press("ArrowRight")
        assert crank.get_attribute("aria-valuenow") != initial
    info.press("Enter")
    expect(deck).to_be_visible()
    expect(info).to_have_attribute("aria-expanded", "true")
    if etude or not diesel:
        for _ in range(13):
            page.keyboard.press("Tab")
            assert deck.evaluate("e=>e.contains(document.activeElement)")
    if etude:
        page.keyboard.press("ArrowRight")
        expect(loc("#num")).to_have_text("02")
        page.mouse.move(30, 50)
        page.mouse.wheel(0, 100)
        expect(loc("#num")).to_have_text("03")
        for button in loc("nav button").all():
            button.click()
            b = loc("#copy").bounding_box()
            assert b["y"] >= 0 and b["y"]+b["height"] <= height, b
            if path.name == "morphogenesis-primer-review.html":
                # Candidate-only receipt: no internal scrolling or invisible
                # clipping, and every rendered text line fits without
                # overlapping navigation or the dismiss control.
                result = deck.evaluate("""deck => {
                    const box = el => el.getBoundingClientRect();
                    const limits = new DOMRect(0, 0, innerWidth, innerHeight);
                    const within = r => r.left >= limits.left - 1 &&
                        r.top >= limits.top - 1 && r.right <= limits.right + 1 &&
                        r.bottom <= limits.bottom + 1;
                    const hit = (a,b) => a.left < b.right - 1 &&
                        a.right > b.left + 1 && a.top < b.bottom - 1 &&
                        a.bottom > b.top + 1;
                    const errors = [];
                    const checks = [deck, ...deck.querySelectorAll('article,h2,p,nav')];
                    for (const el of checks) {
                        const style = getComputedStyle(el);
                        if (['scroll','auto'].includes(style.overflowX) ||
                            ['scroll','auto'].includes(style.overflowY))
                            errors.push('scrollable: '+el.tagName+'#'+el.id);
                        if (el.scrollWidth > el.clientWidth+2 ||
                            el.scrollHeight > el.clientHeight+2)
                            errors.push('overflow: '+el.tagName+'#'+el.id);
                        if (!within(box(el))) errors.push('out of viewport: '+el.tagName+'#'+el.id);
                    }
                    const controls = [...deck.querySelectorAll('nav button,#close')].map(box);
                    for (const el of deck.querySelectorAll('#heading,#copy')) {
                        const range = document.createRange(); range.selectNodeContents(el);
                        for (const r of range.getClientRects()) {
                            if (!within(r)) errors.push('text clipped: '+el.id);
                            if (controls.some(c => hit(r,c))) errors.push('control overlap: '+el.id);
                        }
                    }
                    for (const c of controls) if (!within(c)) errors.push('control out of viewport');
                    return {slide:deck.querySelector('#num').textContent, errors};
                }""")
                print("PRIMER fit/no-scroll", width, height, result, flush=True)
                assert not result["errors"], result
    else:
        loc("#unitIndex button").first.click()
        expect(loc("#unitTitle")).to_be_visible()
        loc("#backAtlas").click()
        loc("#operationStart").click()
        loc("#turnNext").click()
        loc("#backAtlas").click()
        loc("#testStart").click()
        count = loc("#unitIndex button").count()
        for _ in range(count):
            loc("#answers button").first.click()
            expect(loc("#feedback")).to_contain_text("Score")
            loc("#nextQuestion").click()
        expect(loc("#result")).to_contain_text("/"+str(count))
    page.keyboard.press("Escape")
    expect(deck).to_be_hidden()
    expect(info).to_be_focused()
    info.tap()
    expect(deck).to_be_visible()
    page.mouse.click(5, 5)
    expect(deck).to_be_hidden()
    info.click()
    loc("#close").click()
    expect(deck).to_be_hidden()
    assert page.evaluate("starts") == 0
    if loc("#soundToggle").count():
        sound = loc("#soundToggle")
        sound.click()
        expect(sound).to_have_attribute("aria-pressed", "true")
        assert page.evaluate("starts") == 1
        sound.click()
        expect(sound).to_have_attribute("aria-pressed", "false")
    assert not errors, errors
    page.close()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--diesel", type=Path)
    args = parser.parse_args()
    if not __debug__:
        raise RuntimeError("Run without Python optimization to preserve checks")
    with TemporaryDirectory() as tmp, sync_playwright() as pw:
        valid = render(reference())
        bad = Path(tmp)/"invalid.html"
        for defect in ('<input type="range">', '<div id="info"></div>', '<audio autoplay>',
                       '<script src="remote.js"></script>', '<style>x{background:url(a.png)}</style>'):
            bad.write_text(valid + defect)
            run = subprocess.run([sys.executable, ROOT/"production/verify.py", bad], capture_output=True)
            assert run.returncode == 1 and b"FAIL:" in run.stdout, defect
        files = list(ROOT.glob("*.html"))
        for name, data in [("rebuilt", reference()), ("wheel", project(ROOT/"tests/wheel"))]:
            path = Path(tmp)/(name+".html")
            path.write_text(render(data))
            files.append(path)
        if args.diesel:
            pinned("diesel", args.diesel)
            files.append(args.diesel.resolve())
        subprocess.run([sys.executable, ROOT/"production/verify.py", *files], check=True)
        browser = pw.chromium.launch(executable_path=os.getenv("CHROMIUM"))
        for path in files:
            for viewport in [(1280, 800, False), (390, 844, True)]:
                check(browser, path, *viewport)
        browser.close()
        print("Browser checks passed")


if __name__ == "__main__":
    main()
