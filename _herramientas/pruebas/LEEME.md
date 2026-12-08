# Pruebas automáticas

Requisitos (una vez): Python 3, Google Chrome instalado, y en la carpeta del proyecto:

    pip install playwright
    npm install axe-core --no-save

Ejecutar desde la carpeta del proyecto:

    python _herramientas/verificar.py            # estructura, metadatos, enlaces internos, sitemap
    python _herramientas/pruebas/navegador.py    # Chrome en móvil/tablet/escritorio, claro/oscuro, errores de consola y CSP
    python _herramientas/pruebas/axe.py          # accesibilidad WCAG 2.1 AA (axe-core)
    python _herramientas/pruebas/final.py        # sin JavaScript, 320 px, teclado, 404 y bloqueo de CSP

Meta: 0 errores y 0 violaciones. Las capturas quedan en `_pruebas-salida/` (no se sube a GitHub).
