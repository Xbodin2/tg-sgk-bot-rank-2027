import os, time, json
from playwright.sync_api import sync_playwright
URL="https://github.com/Xbodin2/tg-sgk-bot-rank-2027?v=%d"%int(time.time())
os.makedirs("/root/sgk2027/shots", exist_ok=True)
with sync_playwright() as pw:
    b=pw.chromium.launch(headless=True,args=["--no-sandbox","--disable-dev-shm-usage"])
    ctx=b.new_context(viewport={"width":1400,"height":950},locale="zh-CN",
        user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/141.0.0.0 Safari/537.36")
    p=ctx.new_page(); p.set_default_timeout(60000)
    p.goto(URL,wait_until="domcontentloaded")
    p.wait_for_timeout(7000)
    print("title:",p.title())
    data=p.evaluate("""()=>{
      const a=document.querySelector('article.markdown-body')||document.querySelector('article')||document.querySelector('#readme');
      if(!a) return {err:'no_readme'};
      const h4=[...a.querySelectorAll('h4')];
      const imgs=[...a.querySelectorAll('img')];
      let bad=[];
      h4.forEach((h,ix)=>{let ok=false,s=h.nextElementSibling;for(let i=0;i<4&&s;i++){if(s.querySelector&&s.querySelector('a[href^="https://t.me/"]'))ok=true;s=s.nextElementSibling;} if(!ok)bad.push(ix+1);});
      const tbl=a.querySelectorAll('table').length;
      return {h4:h4.length, links:a.querySelectorAll('a[href^="https://t.me/"]').length,
              imgs:imgs.length, broken:imgs.filter(i=>!i.complete||i.naturalWidth===0).length,
              itemsWithoutLink:bad.length, badIdx:bad.slice(0,8), tables:tbl};
    }""")
    print("DOM:",json.dumps(data,ensure_ascii=False))
    p.screenshot(path="/root/sgk2027/shots/a_top.jpg",quality=62,type="jpeg")
    el=p.query_selector("text=全量榜单总览")
    if el:
        el.scroll_into_view_if_needed(); p.wait_for_timeout(1500); p.mouse.wheel(0,200); p.wait_for_timeout(1200)
        p.screenshot(path="/root/sgk2027/shots/b_table.jpg",quality=62,type="jpeg")
    el=p.query_selector("text=逐条点评")
    if el:
        el.scroll_into_view_if_needed(); p.wait_for_timeout(2500); p.mouse.wheel(0,260); p.wait_for_timeout(1800)
        p.screenshot(path="/root/sgk2027/shots/c_detail.jpg",quality=62,type="jpeg")
    m=b.new_context(viewport={"width":390,"height":844},is_mobile=True,has_touch=True,device_scale_factor=2,
        user_agent="Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1")
    mp=m.new_page(); mp.goto(URL,wait_until="domcontentloaded"); mp.wait_for_timeout(6000)
    mp.evaluate("window.scrollTo(0, document.body.scrollHeight*0.30)"); mp.wait_for_timeout(2500)
    mp.screenshot(path="/root/sgk2027/shots/d_mobile.jpg",quality=62,type="jpeg")
    print("shots done")
    b.close()
