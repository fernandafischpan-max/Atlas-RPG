"""Optional local UI integration test: pip install playwright; install Chromium if needed."""
import os, subprocess, tempfile, time, urllib.request, shutil, socket
from pathlib import Path
from playwright.sync_api import sync_playwright
root = Path(__file__).resolve().parents[1]
with tempfile.TemporaryDirectory(prefix='atlas-browser-') as tmp:
    with socket.socket() as sock:
        sock.bind(('127.0.0.1',0)); port=sock.getsockname()[1]
    origin=f'http://127.0.0.1:{port}'
    env={**os.environ,'PORT':str(port),'HOST':'127.0.0.1','APP_ORIGIN':origin,'DB_PATH':str(Path(tmp)/'game.sqlite'),'AI_API_KEY':'','COOKIE_SECURE':'false'}
    server=subprocess.Popen(['node','src/server.js'],cwd=root,env=env,stdout=subprocess.DEVNULL,stderr=subprocess.PIPE)
    try:
        for _ in range(50):
            try: urllib.request.urlopen(origin,timeout=1).close();break
            except OSError: time.sleep(.1)
        else: raise RuntimeError('server not ready')
        with sync_playwright() as p:
            executable=os.getenv('CHROMIUM_PATH') or shutil.which('chromium')
            browser=p.chromium.launch(executable_path=executable,args=['--no-sandbox'] if os.getuid()==0 else [])
            errors=[]
            a=browser.new_page(viewport={'width':1280,'height':800});a.on('pageerror',lambda e:errors.append(str(e)))
            a.goto(origin);f=a.locator('form').nth(1);f.locator('[name=email]').fill('owner@example.test');f.locator('[name=password]').fill('example passphrase 123');f.locator('button').click();a.get_by_role('heading',name='Criar servidor').wait_for();f=a.locator('form').filter(has=a.locator('[name=yearSeconds]')).first;f.locator('[name=nickname]').fill('Owner');f.locator('[name=name]').fill('World UI test');f.locator('[name=visibility]').select_option('public');f.locator('[name=epoch]').select_option('1933');f.locator('button').click();a.get_by_role('button',name='Servidor',exact=True).wait_for();a.get_by_role('button',name='Servidor',exact=True).click();a.get_by_label('País do participante').first.select_option('BR');a.get_by_role('button',name='Atribuir',exact=True).first.click();a.get_by_role('button',name='Decisões',exact=True).click();a.get_by_label('Descreva sua decisão').fill('Reforma de teste');a.get_by_role('button',name='Registrar decisão').click();a.get_by_text('Reforma de teste',exact=False).wait_for();
            a.get_by_role('button',name='English',exact=True).click();a.get_by_role('heading',name='Annual decisions').wait_for();a.locator('#theme').click();assert a.locator('html').get_attribute('class')=='dark';
            for tab,title in [('Economy','Resources and economy'),('Military','Simulated wars'),('Politics','Politics and dependency relations'),('Events','World events'),('Diplomacy','Diplomacy and international market'),('Memory','World historical memory')]:
                a.get_by_role('button',name=tab,exact=True).click();a.get_by_role('heading',name=title,exact=True).wait_for()
            b=browser.new_page(viewport={'width':390,'height':844},is_mobile=True,has_touch=True);b.on('pageerror',lambda e:errors.append(str(e)));b.goto(origin);f=b.locator('form').nth(1);f.locator('[name=email]').fill('member@example.test');f.locator('[name=password]').fill('second passphrase 123');f.locator('button').click();b.locator('form').filter(has=b.get_by_role('button',name='Participar',exact=True)).locator('[name=nickname]').fill('Member');b.get_by_role('button',name='Participar',exact=True).click();b.get_by_role('button',name='Mapa',exact=True).wait_for();b.get_by_role('button',name='Servidor',exact=True).click();assert b.get_by_role('button',name='Atribuir',exact=True).count()==0;assert b.evaluate('document.documentElement.scrollWidth <= innerWidth + 1');b.get_by_role('button',name='English',exact=True).click();b.get_by_role('button',name='Politics',exact=True).click();b.get_by_role('heading',name='Politics and dependency relations').wait_for();assert b.evaluate('document.documentElement.scrollWidth <= innerWidth + 1');assert not errors,errors
            print('PASS: desktop registration, world creation, assignment, decision, tabs, English, dark theme.');print('PASS: second user, mobile join, restricted admin, English, no horizontal overflow, no JavaScript errors.');browser.close()
    finally:
        server.terminate();server.wait(timeout=10)
