from playwright.sync_api import sync_playwright
css="""<style>@font-face{font-family:R;src:url(file:///tmp/w/Rubik.ttf);font-weight:300 900}body{margin:0;background:transparent;width:1080px;height:1920px;position:relative;font-family:R}
.g{position:absolute;left:0;right:0;top:0;height:900px;background:linear-gradient(rgba(20,16,20,.55),rgba(20,16,20,0))}
.t{position:absolute;left:0;right:0;top:330px;text-align:center;font-weight:800;font-size:96px;line-height:1.08;color:#fff;text-shadow:0 3px 6px rgba(45,36,42,.7),0 6px 22px rgba(45,36,42,.6)}.t b{font-weight:800;color:#00E5FF}.s{font-size:60px;font-weight:700}</style>"""
T={'he':"<div class=g></div><div class=t dir=rtl><b>מחר:</b><br>מטרה אחת לשנה<br><span class=s>למה חמש מטרות מאטות?</span></div>",
   'en':"<div class=g></div><div class=t><b>Tomorrow:</b><br>One surf goal<br>for 2027<br><span class=s>Why five slow you down</span></div>"}
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1080,'height':1920})
    for k,h in T.items():
        open('/tmp/w/x.html','w').write(css+h); pg.goto('file:///tmp/w/x.html'); pg.wait_for_timeout(500)
        pg.screenshot(path=f'/tmp/w/tz_{k}.png',omit_background=True)
    b.close()
