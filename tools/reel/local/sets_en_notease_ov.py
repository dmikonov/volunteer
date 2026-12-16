from playwright.sync_api import sync_playwright
css="""<style>@font-face{font-family:R;src:url(file:///tmp/media/appkit/Rubik.ttf);font-weight:300 900}body{margin:0;background:transparent;width:1080px;height:1920px;position:relative;font-family:R}
.t{position:absolute;left:0;right:0;top:380px;text-align:center;font-weight:800;font-size:92px;line-height:1.02;color:#fff;text-shadow:0 3px 6px rgba(45,36,42,.6),0 6px 22px rgba(45,36,42,.5)}.t b{font-weight:800;color:#00E5FF}</style>"""
t8="<div class=t>Period = gap<br><b>between waves</b></div>"
t9="<div class=t>Save it<br><b>for the drive</b></div><div style='position:absolute;left:88px;top:690px'><div id=c style='display:inline-block;padding:30px 30px;background:rgba(45,36,42,.85);border-radius:34px;font:800 44px R;line-height:1.5;color:#fff;white-space:nowrap'>1. 10 min on the sand, count<br>2. Paddle out after the last one<br>3. Skip the first, take the last</div></div>"
t4="<div class=t>1. Count the set<br><b>10 minutes<br>on the sand</b></div>"
t6="<div class=t>3. Skip the first,<br><b>take the last</b></div>"
t7="<div class=t>Nothing behind it?<br><b>Easy paddle back</b></div>"
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport=dict(width=1080,height=1920))
    for n,h in(('t4',t4),('t6',t6),('t7',t7),('t8',t8),('t9',t9)):
        open('/tmp/claude-0/-home-claude-volunteer/42af77ff-75ce-5cab-b5b9-a4d038faa9c0/scratchpad/b/x.html','w').write(css+h); pg.goto('file:///tmp/claude-0/-home-claude-volunteer/42af77ff-75ce-5cab-b5b9-a4d038faa9c0/scratchpad/b/x.html'); pg.wait_for_timeout(400); pg.evaluate("document.fonts.ready")
        if n=='t9': print(pg.evaluate("JSON.stringify(document.getElementById('c').getBoundingClientRect())"))
        pg.screenshot(path='/tmp/claude-0/-home-claude-volunteer/42af77ff-75ce-5cab-b5b9-a4d038faa9c0/scratchpad/b/'+n+'.png',omit_background=True)
