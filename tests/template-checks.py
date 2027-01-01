"""Check the approved content-free template examples in actual offline Chromium."""
from pathlib import Path
from tempfile import TemporaryDirectory
from hashlib import sha256
import os
import subprocess
import sys
from playwright.sync_api import sync_playwright, expect

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "production"))
from build import project, render

EXAMPLES = {
    "etude": "911b33db29b615e205b991337844d3a82ad739d1ba3376614b3f223708ef4074",
    "study-aid": "14cbe880d88417e1ac792a66af1e6c22b07f83346b7a5f38651994274b1fb506",
}

def fit(page):
    errors = page.locator("#deck").evaluate("""deck => {
      const visible = e => e.getClientRects().length && getComputedStyle(e).visibility !== 'hidden';
      const box = e => e.getBoundingClientRect();
      const fits = r => r.left >= -1 && r.top >= -1 &&
        r.right <= innerWidth+1 && r.bottom <= innerHeight+1;
      const overlaps = (a,b) => a.left < b.right-1 && a.right > b.left+1 &&
        a.top < b.bottom-1 && a.bottom > b.top+1;
      const result=[];
      const panels=[deck,...deck.querySelectorAll('article,#atlas,#studyPanel,nav,#unitIndex,#operationControls,#answers')].filter(visible);
      for(const e of panels){
        const s=getComputedStyle(e);
        // Auto overflow is inert when content fits. Reject actual
        // overflow (also if hidden), forced scrollbars and scrollbar gutters;
        // do not confuse a dormant legacy CSS declaration with a scrollbar.
        if(s.overflowX==='scroll'||s.overflowY==='scroll')
          result.push('forced scrollbar '+e.id);
        if(e.scrollWidth>e.clientWidth||e.scrollHeight>e.clientHeight)
          result.push('overflow '+e.id+': '+e.scrollWidth+'/'+e.clientWidth+' '+e.scrollHeight+'/'+e.clientHeight);
        const gutterX=e.offsetWidth-e.clientWidth-parseFloat(s.borderLeftWidth)-parseFloat(s.borderRightWidth);
        const gutterY=e.offsetHeight-e.clientHeight-parseFloat(s.borderTopWidth)-parseFloat(s.borderBottomWidth);
        if(gutterX>2||gutterY>2)result.push('scrollbar gutter '+e.id);
        if(!fits(box(e)))result.push('panel out of viewport '+e.id);
      }
      const buttons=[...deck.querySelectorAll('button')].filter(visible);
      const controls=buttons.map(box);
      controls.forEach(r=>{if(!fits(r))result.push('control out of viewport')});
      for(const e of buttons)if(e.scrollWidth>e.clientWidth+2||e.scrollHeight>e.clientHeight+2)
        result.push('button content clipped '+e.id);
      for(const e of [...deck.querySelectorAll('h2,p')].filter(visible)){
        const range=document.createRange();range.selectNodeContents(e);
        for(const r of range.getClientRects()){
          if(!fits(r))result.push('text clipped '+e.id);
          if(controls.some(c=>overlaps(r,c)))result.push('text/control overlap '+e.id);
        }
      }
      return result;
    }""")
    assert not errors, errors

def check(browser, path, family, width, height, reduced):
    print("TEMPLATE", family, width, height, reduced, flush=True)
    page = browser.new_page(viewport={"width":width,"height":height}, offline=True,
                            has_touch=True, reduced_motion="reduce" if reduced else "no-preference")
    page.set_default_timeout(4000)
    errors = []
    page.on("pageerror", lambda error: errors.append(str(error)))
    page.on("console", lambda msg: errors.append(msg.text) if msg.type=="error" else None)
    page.on("request", lambda request: errors.append(request.url) if request.url!=path.as_uri()
            and not request.url.startswith(("data:","blob:")) else None)
    page.add_init_script("""window.soundStarts=0;
      if(window.AudioContext)window.AudioContext=class extends AudioContext{
        constructor(...a){super(...a);window.soundStarts++}};
      const play=HTMLMediaElement.prototype.play;
      HTMLMediaElement.prototype.play=function(){window.soundStarts++;return play.call(this)};
    """)
    page.goto(path.as_uri())
    loc=page.locator
    info,deck=loc("#info"),loc("#deck")
    expect(deck).to_be_hidden()
    expect(info).to_have_css("color","rgb(255, 208, 138)")
    box=info.bounding_box()
    assert box["width"]==box["height"]==48 and box["x"]==width-64 and box["y"]==height-64,box
    title=loc("#editorial h1").bounding_box()
    assert title["x"]<50 and title["y"]>height*.6 and title["x"]+title["width"]<box["x"], title
    assert page.locator("button").evaluate_all("els=>els.filter(e=>e.getClientRects().length).map(e=>e.id)")==["info"]
    assert not loc('input[type="range"]').count()
    assert page.evaluate("soundStarts")==0
    if family=="etude":
        field=loc("#field")
        initial=field.evaluate("e=>e.toDataURL()")
        page.touchscreen.tap(width*.5,height*.4)
        expect(loc("#editorial")).to_have_class("receded")
        if reduced: assert field.evaluate("e=>e.toDataURL()")!=initial
        before=field.evaluate("e=>e.toDataURL()")
        field.press("ArrowRight")
        if reduced: assert field.evaluate("e=>e.toDataURL()")!=before
        info.press("Enter")
        expect(deck).to_be_visible()
        for i,button in enumerate(loc("nav button").all(),1):
            button.click()
            expect(loc("#num")).to_have_text(f"{i:02d}")
            fit(page)
        assert loc("nav button").count()==3
    else:
        # Direct hotspot on the mechanism, then the same target by keyboard.
        point=loc("#parts > g").first.evaluate("""e=>{
          const r=e.getBoundingClientRect();
          for(let i=1;i<10;i++)for(let j=1;j<10;j++){
            const x=r.left+r.width*i/10,y=r.top+r.height*j/10;
            if(e.contains(document.elementFromPoint(x,y)))return {x,y};
          }
          return null;
        }""")
        assert point, "no direct pointer target"
        page.touchscreen.tap(point["x"],point["y"])
        expect(loc("#unitTitle")).to_have_text("Alpha")
        fit(page)
        page.keyboard.press("Escape")
        expect(deck).to_be_hidden()
        loc("#parts > g").nth(1).press("Enter")
        expect(loc("#unitTitle")).to_have_text("Beta")
        fit(page)
        loc("#backAtlas").click()
        fit(page)
        loc("#operationStart").click()
        previous=loc("#parts").get_attribute("transform")
        loc("#turnNext").click()
        assert loc("#parts").get_attribute("transform")!=previous
        fit(page)
        loc("#backAtlas").click()
        loc("#testStart").click()
        for _ in range(3):
            fit(page)
            loc("#answers button").first.click()
            expect(loc("#feedback")).to_contain_text("Score")
            fit(page)
            loc("#nextQuestion").click()
        expect(loc("#result")).to_contain_text("/3")
        fit(page)
    for _ in range(8):
        page.keyboard.press("Tab")
        assert deck.evaluate("el=>el.contains(document.activeElement)")
    page.keyboard.press("Escape")
    expect(deck).to_be_hidden()
    expect(info).to_be_focused()
    info.tap()
    expect(deck).to_be_visible()
    page.mouse.click(5,5)
    expect(deck).to_be_hidden()
    info.click()
    loc("#close").click()
    expect(deck).to_be_hidden()
    assert page.evaluate("soundStarts")==0
    assert not errors,errors
    page.close()
    print("TEMPLATE PASS",family,width,height,flush=True)

def main():
    with TemporaryDirectory() as tmp, sync_playwright() as pw:
        browser=pw.chromium.launch(executable_path=os.getenv("CHROMIUM"))
        for family,digest in EXAMPLES.items():
            data=render(project(ROOT/"production"/"examples"/family)).encode("utf-8")
            assert sha256(data).hexdigest()==digest, (family,"approved artifact changed")
            path=Path(tmp)/(family+".html")
            path.write_bytes(data)
            subprocess.run([sys.executable,str(ROOT/"production"/"verify.py"),str(path)],check=True)
            for width,height,reduced in [(1280,800,False),(390,844,True)]:
                check(browser,path,family,width,height,reduced)
        browser.close()
    print("Approved placeholder template checks passed")

if __name__=="__main__":
    main()
