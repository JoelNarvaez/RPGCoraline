# Coraline y la puerta secreta

Juego de decisiones en Python con pygame, basado en *Coraline* de Neil Gaiman. Proyecto final de Python (UAA). Proyecto escolar con fines académicos; *Coraline* es obra de Neil Gaiman.

**Autores:** Joel Narváez Martínez y Wendy Valadez

## Entregables

- Juego: `dist/CoralineRPG.exe` (o `python main.py`, ver abajo)
- Árbol de decisiones: [`docs/arbol_decisiones.html`](docs/arbol_decisiones.html) (se abre en el navegador)
- Demostración y explicación técnica: [`docs/Demostracion_y_Explicacion_Tecnica.docx`](docs/Demostracion_y_Explicacion_Tecnica.docx) (rutas de ejemplo, capturas y estructuras de programación)

Para contar las decisiones: `python -m herramientas.verificador` (339 escenas, 311 decisiones, 70 de ellas de la ruta del libro). El juego tiene 10 finales, en `historia/finales.json`.

## Cómo ejecutarlo

Requisitos: Python 3.10 o superior.

1. Abrir una terminal en la carpeta del proyecto.
2. Crear y activar un entorno virtual:

   ```bash
   python -m venv .venv
   .venv\Scripts\activate          # Windows
   source .venv/bin/activate         # Linux o macOS
   ```

3. Instalar las dependencias (solo pygame-ce):

   ```bash
   pip install -r requirements.txt
   ```

4. Ejecutar el juego:

   ```bash
   python main.py
   ```

El juego abre en pantalla completa.

## Controles

| Tecla | Acción |
|---|---|
| Clic o 1 a 4 | Elegir una opción |
| Clic o Espacio | Mostrar el texto completo |
| G | Guardar la partida |
| I | Inventario y estadísticas |
| M | Quitar o regresar la música |
| Esc | Volver al menú |
| F11 | Pantalla completa o ventana |

## Ejecutable

`dist/CoralineRPG.exe` se abre con doble clic en Windows, sin instalar Python. Las partidas se guardan en una carpeta `partidas` junto al `.exe`.

Para volver a generarlo (con el entorno virtual activado):

```bash
pip install pyinstaller
pyinstaller --onefile --windowed --name CoralineRPG --add-data "historia;historia" --add-data "recursos;recursos" main.py
```

## Estructura del proyecto

```
main.py                   Abre la ventana y repite el ciclo: eventos, actualizar y dibujar
config.py                 Tamaño de ventana, colores, rutas, velocidades y volumen
requirements.txt          Dependencias (pygame-ce)

juego/                    Lógica del juego (no usa pygame)
  motor.py                Carga la historia, aplica las decisiones, revisiones y elige el final
  partida.py              Estado de la partida, guardar y cargar, validar el nombre, finales descubiertos
  estadisticas.py         Valentía, cordura y confianza del gato
  inventario.py           Objetos de Coraline
  recuerdos.py            Decisiones que se recuerdan y cambian escenas más adelante

interfaz/                 Todo lo que se ve y se oye (usa pygame)
  pantalla_intro.py       Introducción
  pantalla_menu.py        Menú principal
  pantalla_nombre.py      Pide el nombre del jugador
  pantalla_juego.py       Escena con su texto y sus opciones
  pantalla_inventario.py  Objetos y estadísticas
  pantalla_minijuego.py   Instrucciones, minijuego y resultado
  pantalla_final.py       Final animado y resumen de la partida
  musica.py               Música de cada escena y cambios según las decisiones
  animaciones.py          Texto que se escribe solo, fundidos y avisos
  dibujo.py, piezas.py    Texto, botones y paneles
  figuras.py              Figuras de los minijuegos dibujadas con código
  disenos/                Diseños de escena (dónde va el texto y las opciones)
  fondos/                 Escenas en pixel art dibujadas con código, con animación
  minijuegos/             Los 10 tipos de minijuego

historia/                 La historia como datos
  cap01.json ... cap13.json   Escenas y opciones de cada capítulo
  finales.json            Desenlace y los 10 finales

recursos/
  imagenes/               Imágenes del menú y la introducción
  fuentes/                Tipografías
  sonidos/                Música y efectos (generados con código)

herramientas/
  verificador.py          Revisa la historia: decisiones, destinos, textos y recursos
  vista_previa.py         Abre el juego directo en una escena (python -m herramientas.vista_previa cap04_m01)
  generar_musica.py       Compone y genera la música
  generar_arbol.py        Genera docs/arbol_decisiones.html

docs/
  arbol_decisiones.html   Árbol de decisiones de todo el juego
  Demostracion_y_Explicacion_Tecnica.docx
  formato_nodo.md         Cómo se escribe una escena en los JSON
  CREDITOS.md             Créditos de fuentes, música y escenas

partidas/                 Partidas guardadas y finales descubiertos (no se suben al repositorio)
```
