import subprocess,time,sys
from playwright.sync_api import sync_playwright
srv=subprocess.Popen([sys.executable,'-m','http.server','8765'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1)
try:
    with sync_playwright() as p:
        b=p.chromium.launch();g=b.new_page(viewport={'width':390,'height':844});errs=[]
        g.on('pageerror',lambda e:errs.append(str(e)))
        g.goto('http://localhost:8765')
        for h in ['home','guide','how','app']:
            g.click(f'nav a[href="#{h}"]');g.wait_for_selector('#'+h,state='visible',timeout=3000)
            assert g.evaluate('document.documentElement.scrollWidth<=390')
            g.screenshot(path=f'/tmp/{h}.png')
        g.click('#demo')
        for _ in range(4):g.click('#practice')
        assert g.locator('#sim li').count()==4
        assert g.locator('#create').is_disabled()
        assert g.evaluate('document.documentElement.scrollWidth<=390')
        g.screenshot(path='/tmp/shot.png',full_page=True)
        g.click('#runtest');g.wait_for_selector('text=Connect your wallet first.');assert not errs,errs;print('PASS')
finally:srv.kill()
