"""Offline browser fixture: exercises actual dashboard module/CSS with synthetic API data.
Does not access the network or claim a live browser integration test.
"""
import json, os, re, shutil
from pathlib import Path
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[1]
public=root/'public'
module='\n'.join(re.sub(r'^import .*?;\s*$', '', (public/f).read_text(), flags=re.M).replace('export const ', 'const ').replace('export function ', 'function ') for f in ['geography.js','flag-policy.js','flags.js','ideologies.js','country-profile.js','tutorial.js','dashboard.js'])
fixture='''
const app=document.getElementById('app'),el=(tag,text,cls)=>{const n=document.createElement(tag);if(text!==undefined)n.textContent=text;if(cls)n.className=cls;return n;};const tr=(pt,en)=>LANG==='pt'?pt:en;const errors=[];const run=async(fn)=>{try{await fn();}catch(e){errors.push(e.message);throw e;}};const button=(text,fn,primary=false)=>{const b=el('button',text,primary?'primary':'');b.type='button';b.onclick=()=>run(fn);return b;};
const countries=[{entity_id:'BR',name_pt:'Brasil',name_en:'Brazil',kind:'state',user_id:'u',epoch:1933},{entity_id:'DE',name_pt:'Alemanha',name_en:'Germany',kind:'state',epoch:1933},{entity_id:'IN',name_pt:'Índia',name_en:'India',kind:'dependent',parent_id:'GB',epoch:1933}];
const rows=[{metric:'population',value:35000000,unit:'persons',confidence:'estimate',reference_year:1933,source:'Synthetic test data',notes:'Not historical'},{metric:'gdp_ppp',value:40000000000,unit:'international dollars (2011)',confidence:'model_estimate',origin_year:1933,source:'Synthetic test data'},{metric:'gdp_nominal',value:null,unit:'USD current',confidence:'unavailable'},{metric:'military_personnel',value:100000,unit:'persons',confidence:'estimate',reference_year:1933,source:'Synthetic test data'}];
const w={id:'w',epoch:1933,current_year:1933,countries,map:{geojson:{features:[{properties:{entity_id:'BR'},geometry:{type:'Polygon',coordinates:[[[-60,-5],[-45,-5],[-45,-25],[-60,-25],[-60,-5]]]}}]},source:'Synthetic test',notes:'Not historical'},game:{wars:[],politics:[],entity:'BR',resources:[{entity_id:'BR',resource:'iron_steel',stock:0,annual_production:1234,unit:'tons',source:'Synthetic test'}],agreements:[]}};
const api=async(path)=>({country:countries.find(c=>path.endsWith(c.entity_id)),simulation:rows,reference:rows,context:[{metric:'military_expenditure',value:1234,unit:'USD current',reference_year:1933,confidence:'estimate',source:'Synthetic test'}],estimates:[],derived:[]});
dashboard(w,{app,lang:LANG,el,button,api,run,open:async()=>{},tr,user:{id:'u'}});window.fixtureErrors=errors;
'''
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path=os.getenv('CHROMIUM_PATH') or shutil.which('chromium'),args=['--no-sandbox'] if os.getuid()==0 else [])
    for lang,width in [('pt',1280),('en',390)]:
        page=browser.new_page(viewport={'width':width,'height':850},is_mobile=width==390,has_touch=width==390);errs=[];page.on('pageerror',lambda e:errs.append(str(e)))
        page.set_content('<!doctype html><html><head><meta name="viewport" content="width=device-width,initial-scale=1"><style>'+ (public/'style.css').read_text()+'</style></head><body><main class="world-workspace" id="app"></main></body></html>')
        page.evaluate('()=>{const LANG='+json.dumps(lang)+';'+module+'\n'+fixture+'\nwindow.showGuide=()=>openGuide(document,LANG);}')
        page.locator('.country-details h3').wait_for()
        page.locator('.country-kpis').wait_for();assert page.locator('.country-flag').count()==3
        page.locator('.country-data-tabs button').nth(2).click();assert page.locator('.country-data-body').get_by_text('Despesa militar' if lang=='pt' else 'Military expenditure',exact=True).count()==1
        page.locator('.country-data-tabs button').nth(3).click();assert page.locator('.country-data-body').get_by_text('Contexto da época' if lang=='pt' else 'Period context',exact=True).count()==1
        page.locator('.atlas-tools select').select_option('flags');assert page.locator('[data-country="BR"]').first.get_attribute('fill')=='url(#atlas-flag-BR)'
        page.locator('.atlas-right>input').fill('Alemanha' if lang=='pt' else 'Germany');assert page.locator('.atlas-country-list button').count()==1;page.locator('.atlas-country-list button').first.click();page.wait_for_function("document.querySelector('.country-details h3')?.textContent === "+json.dumps('Alemanha' if lang=='pt' else 'Germany'))
        page.evaluate("document.documentElement.classList.add('dark')");assert page.evaluate('document.documentElement.scrollWidth <= innerWidth + 1');assert not errs,errs;assert page.evaluate('window.fixtureErrors.length')==0
        page.evaluate('window.showGuide()');page.locator('dialog').wait_for();assert page.locator('dialog .guide-step').count()==8;page.locator('dialog nav button').nth(1).click();assert page.locator('dialog .guide-step').count()==22;page.locator('dialog input').fill('Marx');assert page.locator('dialog .guide-step').count()==1;page.locator('dialog header button, dialog > div > button').first.click();page.locator('dialog').wait_for(state='detached')
        print(f'PASS: {lang}, {width}px, flag rendering, filter, tabs, map mode, dark theme, no horizontal overflow or JS errors.');page.close()
    browser.close()
