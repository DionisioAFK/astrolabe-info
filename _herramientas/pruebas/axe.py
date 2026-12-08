import os
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),'..','..'))
OUT=os.path.join(ROOT,'_pruebas-salida');os.makedirs(OUT,exist_ok=True)
AXE_JS=os.environ.get('AXE_JS',os.path.join(ROOT,'node_modules','axe-core','axe.min.js'))
import sys, subprocess, time, json
from playwright.sync_api import sync_playwright
axe=open(AXE_JS,encoding='utf-8').read()
srv=subprocess.Popen([sys.executable,'-m','http.server','8767','--directory',ROOT],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); time.sleep(1)
pages=['index.html','ayuda-gratuita.html','guias/primer-mes-quebec.html','guias/entrada-expres-3-noviembre-2026.html','quienes-somos.html','contacto.html','privacidad.html','aviso-legal.html','mapa-del-sitio.html','_borradores/cursos-frances-gratis-quebec.html','_borradores/aumento-arriendo-quebec-como-responder.html','_borradores/historial-credito-canada-desde-cero.html']
total=0
try:
  with sync_playwright() as p:
    b=p.chromium.launch(channel='chrome',headless=True)
    for scheme in ['light','dark']:
      ctx=b.new_context(viewport={'width':1280,'height':900},color_scheme=scheme,reduced_motion='reduce')
      for pg in pages:
        page=ctx.new_page(); page.goto('http://localhost:8767/'+pg,wait_until='networkidle')
        page.add_script_tag(content=axe) if False else page.evaluate(axe)
        r=page.evaluate("axe.run({runOnly:{type:'tag',values:['wcag2a','wcag2aa','wcag21a','wcag21aa','best-practice']}})")
        for v in r['violations']:
            total+=1
            print(scheme,pg,v['id'],v['impact'],len(v['nodes']),'nodos |',v['help'])
            for n in v['nodes'][:2]: print('    ',n['target'],(n.get('failureSummary') or '')[:200].replace('\n',' '))
        page.close()
      ctx.close()
    b.close()
finally: srv.terminate()
print('violaciones totales:',total)
