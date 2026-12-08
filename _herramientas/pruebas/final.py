import os
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),'..','..'))
OUT=os.path.join(ROOT,'_pruebas-salida');os.makedirs(OUT,exist_ok=True)
AXE_JS=os.environ.get('AXE_JS',os.path.join(ROOT,'node_modules','axe-core','axe.min.js'))
import sys,subprocess,time,json
from playwright.sync_api import sync_playwright
pages=['index.html','ayuda-gratuita.html','guias/primer-mes-quebec.html','guias/entrada-expres-3-noviembre-2026.html','quienes-somos.html','contacto.html','privacidad.html','aviso-legal.html','mapa-del-sitio.html','404.html']
srv=subprocess.Popen([sys.executable,'-m','http.server','8773','--directory',ROOT],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1)
try:
  with sync_playwright() as p:
    b=p.chromium.launch(channel='chrome',headless=True)
    # 1) sin JavaScript: el texto debe verse
    ctx=b.new_context(viewport={'width':1280,'height':800},java_script_enabled=False);pg=ctx.new_page()
    for u in pages:
        pg.goto('http://localhost:8773/'+u,wait_until='load')
        txt=pg.evaluate("document.body.innerText.length")
        vis=pg.evaluate("Array.from(document.querySelectorAll('h1,h2,h3,p')).filter(e=>{const s=getComputedStyle(e);return s.visibility==='hidden'||s.opacity==='0'}).length")
        print('sinJS',u,'texto',txt,'ocultos',vis)
    ctx.close()
    # 2) 320 px (reflujo) y zoom
    ctx=b.new_context(viewport={'width':320,'height':640});pg=ctx.new_page()
    for u in pages:
        pg.goto('http://localhost:8773/'+u,wait_until='networkidle')
        ov=pg.evaluate("document.documentElement.scrollWidth-document.documentElement.clientWidth")
        if ov>0:print('DESBORDE 320',u,ov)
    print('320px revisado')
    ctx.close()
    # 3) teclado: foco visible y orden
    ctx=b.new_context(viewport={'width':1280,'height':800});pg=ctx.new_page()
    pg.goto('http://localhost:8773/index.html',wait_until='networkidle')
    nof=0;seen=[]
    for i in range(25):
        pg.keyboard.press('Tab')
        info=pg.evaluate("(()=>{const e=document.activeElement;if(!e||e===document.body)return null;const s=getComputedStyle(e);return {t:e.tagName,txt:(e.innerText||e.getAttribute('aria-label')||'').slice(0,30),out:s.outlineStyle+' '+s.outlineWidth,sh:s.boxShadow!=='none'}})()")
        if info and info['out'].startswith('none') and not info['sh']: nof+=1;print('SIN FOCO VISIBLE',info)
        seen.append(info['txt'] if info else None)
    print('primeros focos:',seen[:6],'sin foco visible:',nof)
    pg.keyboard.press('Home')
    # Skip link
    pg.goto('http://localhost:8773/index.html');pg.keyboard.press('Tab')
    print('primer foco:',pg.evaluate("document.activeElement.innerText"))
    # 4) 404 de verdad
    r=pg.goto('http://localhost:8773/no-existe.html');print('404 status',r.status)
    # 5) CSP real: una petición externa debe estar bloqueada
    pg.goto('http://localhost:8773/index.html',wait_until='networkidle')
    res=pg.evaluate("fetch('https://example.com').then(()=>'permitido').catch(()=> 'bloqueado')")
    print('fetch externo:',res)
    b.close()
finally: srv.terminate()
