"""Browser/real API integration with an intercepted transport for restricted environments.
The browser executes the actual UI; a Python relay forwards JSON calls to the temporary
Node server. Does not test native network navigation, cookies or production connectivity.
"""
import json, os, re, shutil, socket, subprocess, tempfile, time, urllib.request, urllib.error
from pathlib import Path
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[1]; public=root/'public'
modules=['geography.js','flag-policy.js','flags.js','ideologies.js','country-profile.js','tutorial.js','dashboard.js','app.js']
source='\n'.join(re.sub(r'^import .*?;\s*$', '', (public/f).read_text(),flags=re.M).replace('export const ','const ').replace('export function ','function ') for f in modules)
html=re.sub(r'<script[^>]+src="/app.js"[^>]*></script>','',(public/'index.html').read_text()).replace('<link rel="stylesheet" href="/style.css">','<style>'+(public/'style.css').read_text()+'</style>')
with tempfile.TemporaryDirectory(prefix='atlas-browser-relay-') as tmp:
    with socket.socket() as sock:
        sock.bind(('127.0.0.1',0));port=sock.getsockname()[1]
    base=f'http://127.0.0.1:{port}'; env={**os.environ,'HOST':'127.0.0.1','PORT':str(port),'APP_ORIGIN':base,'DB_PATH':str(Path(tmp)/'game.sqlite'),'ATLAS_EXTERNAL_DATA':'false','ATLAS_AI_PROBE':'false','AI_API_KEY':'','COOKIE_SECURE':'false'}
    server=subprocess.Popen(['node','src/server.js'],cwd=root,env=env,stdout=subprocess.DEVNULL,stderr=subprocess.PIPE)
    try:
        for _ in range(80):
            try: urllib.request.urlopen(base+'/healthz',timeout=1).close();break
            except OSError: time.sleep(.1)
        else: raise RuntimeError('server did not start')
        with sync_playwright() as p:
            browser=p.chromium.launch(executable_path=os.getenv('CHROMIUM_PATH') or shutil.which('chromium'),args=['--no-sandbox'] if os.getuid()==0 else [])
            errors=[]
            def new_page(width):
                page=browser.new_page(viewport={'width':width,'height':850},is_mobile=width<500,has_touch=width<500); page.on('pageerror',lambda e:errors.append(str(e)))
                cookie=''
                def relay(path,opts):
                    nonlocal cookie
                    assert path.startswith('/api/') and not path.startswith('//')
                    method=opts.get('method','GET');headers={'Origin':base,'Cookie':cookie,'Content-Type':'application/json'}
                    data=opts.get('body');req=urllib.request.Request(base+path,headers=headers,method=method,data=data.encode() if data is not None else None)
                    try: response=urllib.request.urlopen(req,timeout=10)
                    except urllib.error.HTTPError as exc: response=exc
                    with response:
                        if response.headers.get('Set-Cookie'):cookie=response.headers['Set-Cookie'].split(';')[0]
                        return {'status':response.status,'body':json.loads(response.read())}
                page.expose_function('atlasRelay',relay);page.set_content(html)
                page.evaluate("""()=>{const m=new Map();Object.defineProperty(window,'localStorage',{value:{getItem:k=>m.get(k)??null,setItem:(k,v)=>m.set(k,String(v))}});window.fetch=async(path,opts={})=>{const r=await window.atlasRelay(path,opts);return {ok:r.status>=200&&r.status<300,status:r.status,json:async()=>r.body};};}""")
                page.evaluate('(async()=>{'+source+'\n})()');return page
            def register(page,email):
                f=page.locator('form').nth(1);f.locator('[name=email]').fill(email);f.locator('[name=password]').fill('synthetic password 1234');f.locator('button').click();page.get_by_role('heading',name='Criar servidor',exact=True).wait_for()
            a=new_page(1280);register(a,'owner@example.test');f=a.locator('form').filter(has=a.locator('[name=yearSeconds]')).first;f.locator('[name=nickname]').fill('Owner');f.locator('[name=name]').fill('World UI relay');f.locator('[name=visibility]').select_option('public');f.locator('[name=epoch]').select_option('1962');f.locator('button').click();a.get_by_role('button',name='Servidor',exact=True).click();a.get_by_label('País do participante').first.select_option('BR');a.get_by_role('button',name='Atribuir',exact=True).first.click();a.get_by_role('button',name='Decisões',exact=True).click();a.get_by_label('Descreva sua decisão').fill('Reforma de teste');a.get_by_role('button',name='Registrar decisão').click();a.get_by_text('Reforma de teste',exact=False).wait_for();a.get_by_role('button',name='English',exact=True).click();a.get_by_role('heading',name='Annual decisions').wait_for();a.locator('#theme').click();assert a.locator('html').get_attribute('class')=='dark'
            for tab,title in [('Economy','Resources and economy'),('Politics','Simulated civic indicators'),('Events','World events'),('Diplomacy','Diplomacy and international market'),('Memory','World historical memory')]:
                a.get_by_role('button',name=tab,exact=True).click();a.get_by_role('heading',name=title,exact=True).wait_for()
            a.get_by_role('button',name='Identity',exact=True).click();f=a.locator('form').filter(has=a.get_by_role('button',name='Save display identity',exact=True));f.locator('[name=leader]').fill('Test leader');f.locator('[name=government]').fill('Test republic');f.locator('[name=ideology]').fill('Test philosophy');f.get_by_role('button').click();a.get_by_role('button',name='Map',exact=True).click();a.get_by_text('Test leader',exact=True).wait_for();a.get_by_role('button',name='Charts',exact=True).click();a.get_by_text('Observed annual game series',exact=False).wait_for();a.get_by_label('Map mode').select_option('geography');a.get_by_text('NON-HISTORICAL REFERENCE',exact=False).wait_for();a.get_by_role('button',name='Annual report',exact=True).click();a.get_by_role('heading',name='Annual report',exact=True).wait_for();a.get_by_role('button',name='Server',exact=True).click();a.get_by_role('button',name='Check data',exact=True).click();a.get_by_text('Mapped entities:',exact=False).wait_for()
            b=new_page(390);register(b,'member@example.test');b.locator('form').filter(has=b.get_by_role('button',name='Participar',exact=True)).locator('[name=nickname]').fill('Member');b.get_by_role('button',name='Participar',exact=True).click();b.get_by_role('button',name='Mapa',exact=True).wait_for();b.get_by_role('button',name='Servidor',exact=True).click();assert b.get_by_role('button',name='Atribuir',exact=True).count()==0;b.get_by_role('button',name='English',exact=True).click();b.get_by_role('button',name='Politics',exact=True).click();b.get_by_role('heading',name='Politics and dependency relations').wait_for();assert b.evaluate('document.documentElement.scrollWidth <= innerWidth + 1');assert not errors,errors
            print('PASS: actual UI + temporary HTTP API via relay: desktop registration, assignment, decisions, English, dark theme, coverage, new politics/economy screens; second mobile user joins, admin controls hidden; no horizontal overflow or JS errors.');browser.close()
    finally:
        server.terminate();server.wait(timeout=10)
