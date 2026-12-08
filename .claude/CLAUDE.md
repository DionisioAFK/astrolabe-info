# Astrolabe Info — guía para Claude Code

Sitio estático en español sobre inmigración y vida diaria en Canadá y Quebec. Publicado con GitHub Pages desde `main`: https://dionisioafk.github.io/astrolabe-info/ (repo `DionisioAFK/astrolabe-info`). Meta del dueño: crecer, difundirlo en redes y monetizarlo con Google AdSense.

## Sobre el dueño
Vive en Montréal, es de Chile, es nuevo en GitHub y programación. Responde siempre en español, paso a paso y sin jerga. Prefiere soluciones gratuitas y automáticas; no lo mandes a servicios de pago. No puede confirmar cada paso: explica qué hiciste y cómo deshacerlo.

## Reglas de seguridad (no negociables)
1. **Nunca trabajes en `main`.** Crea una rama (`git switch -c nombre`), haz commits, abre un Pull request y deja que el dueño lo fusione. Nada se publica sin su visto bueno.
2. **Cero secretos en el repo**: ni contraseñas, ni claves, ni tokens, ni correos personales. Si algo parece un secreto, detente y avisa.
3. **CSP estricta** (meta en cada página): `script-src 'self'` y `style-src 'self'`. Prohibido: scripts en línea, `onclick=` y similares, atributos `style=`, `<style>` en línea, recursos de otros dominios (fuentes, CDN, imágenes, analítica). Todo va en archivos propios (`js/`, `*.css`, `fonts/`). Se permite JSON-LD.
4. **Sin recopilar datos**: no se agregan cookies, analítica ni formularios que envíen datos sin antes actualizar `privacidad.html` y pedir autorización al dueño. Hoy solo se guarda en `localStorage` la preferencia de tema y de movimiento (`ai-tema`, `ai-mov`).
5. Enlaces externos con `rel="noopener noreferrer"`. Sin contenido mixto (solo https).
6. Antes de añadir una dependencia, pregunta; el sitio no tiene build ni dependencias de ejecución y debe seguir así.
7. No hagas `push --force`, no borres ramas ni historial, no cambies ajustes de GitHub sin pedirlo.

## Estructura
- `index.html`, `ayuda-gratuita.html`, `guias/*.html`: contenido. Legales y confianza: `quienes-somos`, `contacto`, `privacidad`, `aviso-legal`, `mapa-del-sitio`, `404`.
- `styles.css` (base), `motion.css` (color, paisajes, 3D, juego). Los paisajes de fondo cambian por sección con `data-fondo="tema"`; `js/paisajes.js`, `js/escena.js`, `js/motion.js`, `js/juego.js`, `js/cubo.js`, `js/tema.js` (selector de tema y movimiento).
- `sitemap.xml`, `robots.txt`, `novedades.json`, `og-image.png`, `favicon.svg`.
- `_borradores/`: guías en borrador (marcadas noindex). Las carpetas con guion bajo **no se publican** en GitHub Pages.
- `_informe/`: informes del trabajo, preguntas para el dueño y checklist. Léelos primero.
- `_herramientas/`: `verificar.py` (revisión), `publicar-borrador.py`, `cambiar-dominio.py`, `ads.txt.ejemplo`, `pruebas/`.

## Antes de cada cambio y de cada Pull request
    python _herramientas/verificar.py
    python _herramientas/pruebas/navegador.py
    python _herramientas/pruebas/axe.py
    python _herramientas/pruebas/final.py
(Ver `_herramientas/pruebas/LEEME.md` para instalar los requisitos.) Meta: 0 errores y 0 violaciones. `verificar.py --publicar` además exige que no queden campos [PENDIENTE]; hoy fallará por contacto, privacidad y quiénes somos, a propósito.

## Estándares de contenido
- Información de inmigración, impuestos y vivienda: usa solo fuentes oficiales (canada.ca, quebec.ca, RAMQ, TAL, Éducaloi, FCAC), cita la fuente y la fecha de revisión, y no inventes cifras ni plazos. Si no puedes verificar algo, márcalo «Por verificar».
- Nunca prometas resultados migratorios ni des asesoría legal; mantén el descargo de responsabilidad.
- Redacta en español claro y propio. Nada copiado de otros sitios (AdSense exige contenido original).
- Guías nuevas: empieza en `_borradores/` y pasa a `guias/` con `publicar-borrador.py` solo cuando el dueño apruebe.

## Diseño y accesibilidad
- Objetivo WCAG 2.1 AA, contraste suficiente en modo claro y oscuro, foco visible, enlace «Saltar al contenido», un solo `h1`, orden de títulos correcto.
- Todo movimiento debe respetar `prefers-reduced-motion` y el interruptor «Movimiento reducido» (`data-motion="off"`). Cuidado con personas sensibles a la luz.
- Las tarjetas deben quedar limpias y legibles; los paisajes van solo al fondo.
- Las imágenes son ilustraciones propias en SVG. No descargues fotos de otros sitios ni de personas.

## Redes sociales y difusión
- Lleva siempre al sitio: usa `og-image.png` y las metas Open Graph de cada página. Si cambia el dominio, ejecuta `_herramientas/cambiar-dominio.py`.
- No publiques en redes en nombre del dueño ni crees cuentas sin su permiso explícito. Prepara textos y calendarios como borradores para que él los revise.
- Cualquier enlace con parámetros de seguimiento o herramienta de analítica requiere actualizar privacidad y aprobación del dueño.

## AdSense (pendiente)
Hoy hay pocas páginas de contenido propio; es el mayor riesgo de rechazo. Antes de solicitar: más guías originales y verificadas, campos [PENDIENTE] completos, decisión de dominio (`ads.txt` va en la raíz del dominio; una subcarpeta de `github.io` no sirve), mensaje de consentimiento (Ley 25 de Quebec) y revisión legal profesional. Al agregar AdSense hay que ampliar la CSP solo para los dominios de Google y volver a probar todo.

## Automatización existente
- GitHub Actions `.github/workflows/revision.yml`: corre `verificar.py` en cada Pull request y cada lunes (solo lectura).
- Tarea programada en Claude: revisión semanal de solo lectura los domingos por la noche.
