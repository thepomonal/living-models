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


def check_touch_controls(page, width, height, reduced):
    controls = page.locator("#regimes")
    field = page.locator("#field")
    buttons = controls.get_by_role("button")
    names = ["Labyrinth", "Spots", "Bifurcation", "Coral"]
    values = [(0.035, 0.060), (0.030, 0.062),
              (0.0367, 0.0649), (0.0545, 0.062)]

    def model():
        return page.evaluate("""() => {
          let result; const table = console.table;
          console.table = value => { result = value };
          try { morphos.inspect() } finally { console.table = table }
          return result;
        }""")

    def selected(index):
        state = model()
        assert state["regime"] == names[index]
        assert (state["F"], state["K"]) == values[index]
        for i in range(4):
            expect(buttons.nth(i)).to_have_attribute("aria-pressed", str(i == index).lower())

    assert buttons.count() == 5
    selected(0)
    for button in buttons.all():
        box = button.bounding_box()
        assert box["width"] >= 44 and box["height"] >= 44, box
        assert box["x"] >= 0 and box["x"] + box["width"] <= width, box
        assert box["y"] >= 0 and box["y"] + box["height"] < height * .6, box
    for action in ("click", "tap"):
        for i, name in enumerate(names):
            getattr(buttons.nth(i), action)()
            selected(i)
            expect(page.locator("#live")).to_have_text(name + " regime")
        getattr(buttons.nth(4), action)()
        expect(page.locator("#live")).to_have_text("Culture reseeded")
        selected(3)

    if reduced:
        page.touchscreen.tap(width // 2, height // 2)
        disturbed = field.evaluate("e => e.toDataURL()")
        buttons.nth(4).tap()
        assert disturbed != field.evaluate("e => e.toDataURL()")
        expect(page.locator("#live")).to_have_text("Culture reseeded")

    for i, key in enumerate("1234"):
        field.press(key)
        selected(i)
    buttons.nth(1).focus()
    page.keyboard.press("Space")
    selected(1)
    buttons.nth(2).focus()
    page.keyboard.press("Enter")
    selected(2)
    field.press("r")
    expect(page.locator("#live")).to_have_text("Culture reseeded")
    selected(2)
    page.locator("#info").click()
    assert controls.evaluate("e => e.inert")
    page.keyboard.press("Escape")
    assert not controls.evaluate("e => e.inert")
    expect(page.locator("#info")).to_be_focused()
    page.set_viewport_size(dict(width=height, height=width))
    for button in buttons.all():
        box = button.bounding_box()
        assert box["x"] >= 0 and box["x"] + box["width"] <= height, box
        assert box["y"] >= 0 and box["y"] + box["height"] <= width, box
    page.set_viewport_size(dict(width=width, height=height))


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
        if path.name == "morphogenesis-touch-candidate.html":
            check_touch_controls(page, width, height, reduced)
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
