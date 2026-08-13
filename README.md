# PDF Bookmarks -> Obsidian

App de escritorio para Windows que lee el navmap/bookmarks de un PDF y lo
convierte a una lista de encabezados Markdown (`#`, `##`, `###`, ...) que
respeta los niveles de anidación del PDF, lista para pegar en Obsidian.

## Uso

1. Doble clic en `ExtraerMarcadores.exe` (o `python app.py` si corres desde
   codigo fuente).
2. Arrastra un PDF a la ventana, o usa el boton "Seleccionar PDF...".
3. Revisa/edita el texto si hace falta.
4. Boton "Copiar al portapapeles" y pega en Obsidian con `Ctrl+V`.

Si el PDF no tiene marcadores, la app lo indica en la barra de estado en vez
de mostrar una caja vacia.

## Generar el .exe (una sola vez, en Windows)

Requiere Python 3.10+ instalado.

```
build.bat
```

Esto instala las dependencias y genera `dist\ExtraerMarcadores.exe`. Puedes
mover ese archivo a donde quieras (escritorio, etc.).

## Correr sin compilar (para probar cambios)

```
run_dev.bat
```

## Estructura

- `bookmarks.py` — logica de extraccion (PDF -> lista de lineas Markdown).
- `app.py` — interfaz grafica (tkinter + drag-and-drop).
