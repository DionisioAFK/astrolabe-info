import os
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),'..','..'))
OUT=os.path.join(ROOT,'_pruebas-salida');os.makedirs(OUT,exist_ok=True)
AXE_JS=os.environ.get('AXE_JS',os.path.join(ROOT,'node_modules','axe-core','axe.min.js'))
import sys, subprocess, time, json, os
from playwright.sync_api import sync_playwright
ROOT=ROOT
srv=subprocess.Popen([sys.executable,'-m','http.server','8765','--directory',ROOT],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
time.sleep(1.2)
pages=['index.html','ayuda-gratuita.html','guias/primer-mes-quebec.html','guias/entrada-expres-3-noviembre-2026.html','quienes-somos.html','contacto.html','privacidad.html','aviso-legal.html','mapa-del-sitio.html']
if len(sys.argv)>1: pages=sys.argv[1:]
sizes={'movil':(390,844),'tablet':(768,1024),'escritorio':(1280,900)}
res=[]
try:
  with sync_playwright() as p:
    b=p.chromium.launch(channel='chrome',headless=True)
    for name,(w,h) in sizes.items():
      for scheme in ['light','dark'] if name=='movil' else ['light']:
        ctx=b.new_context(viewport={'width':w,'height':h},color_scheme=scheme)
        for pg in pages:
            page=ctx.new_page(); errs=[]; fails=[]
            page.on('console',lambda m,e=errs: e.append(m.text) if m.type in('error','warning') else None)
            page.on('pageerror',lambda x,e=errs: e.append('PAGEERROR '+str(x)))
            page.on('requestfailed',lambda r,f=fails: f.append(r.url))
            page.goto('http://localhost:8765/'+pg,wait_until='networkidle')
            page.wait_for_timeout(400)
            ov=page.evaluate("document.documentElement.scrollWidth-document.documentElement.clientWidth")
            fonts=page.evaluate("Array.from(document.fonts).filter(f=>f.status=='loaded').map(f=>f.family+' '+f.weight)")
            ext=page.evaluate("Array.from(performance.getEntriesByType('resource')).map(r=>r.name).filter(n=>!n.startsWith('http://localhost'))")
            tag=pg.replace('/','_').replace('.html','')
            page.screenshot(path=f'{OUT}/{tag}-{name}-{scheme}.png',full_page=(name!='escritorio' or True))
            res.append(dict(page=pg,size=name,scheme=scheme,overflow_px=ov,errors=errs,failed=fails,fonts=sorted(set(fonts)),external=ext))
            page.close()
        ctx.close()
    b.close()
finally:
    srv.terminate()
bad=0
for r in res:
    flag = r['overflow_px']>0 or r['errors'] or r['failed'] or r['external']
    if flag:
        bad+=1; print('PROBLEMA',json.dumps(r,ensure_ascii=False)[:600])
print('revisadas',len(res),'con problemas',bad)
print('fuentes cargadas ejemplo:',res[0]['fonts'])
