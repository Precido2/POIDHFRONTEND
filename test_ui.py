import subprocess,time,sys
from playwright.sync_api import sync_playwright
srv=subprocess.Popen([sys.executable,'-m','http.server','8765'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1)
try:
    with sync_playwright() as p:
        b=p.chromium.launch();g=b.new_page(viewport={'width':390,'height':844});errs=[]
        g.on('pageerror',lambda e:errs.append(str(e)))
        g.goto('http://localhost:8765');g.click('#demo')
        for _ in range(4):g.click('#practice')
        assert g.locator('#sim li').count()==4
        assert g.locator('#create').is_disabled()
        assert g.evaluate('document.documentElement.scrollWidth<=390')
        g.screenshot(path='/tmp/shot.png',full_page=True)
        assert not errs,errs;print('PASS')
finally:srv.kill()
