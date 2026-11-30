"""Valores fijos del juego: ventana, colores, rutas y tamaños de letra."""

import os
import sys

# Carpeta del proyecto, para que las rutas funcionen desde cualquier lugar.
CARPETA_BASE: str = os.path.dirname(os.path.abspath(__file__))
CARPETA_PARTIDAS: str = os.path.join(CARPETA_BASE, "partidas")

# En el .exe la historia y los recursos van empaquetados, y las partidas se guardan junto al .exe
if getattr(sys, "frozen", False):
    CARPETA_BASE = sys._MEIPASS
    CARPETA_PARTIDAS = os.path.join(os.path.dirname(sys.executable), "partidas")

RUTA_HISTORIA: str = os.path.join(CARPETA_BASE, "historia")
RUTA_PARTIDA: str = os.path.join(CARPETA_PARTIDAS, "partida.json")
RUTA_FINALES: str = os.path.join(CARPETA_PARTIDAS, "finales.json")   # finales descubiertos
RUTA_IMAGENES: str = os.path.join(CARPETA_BASE, "recursos", "imagenes")
RUTA_FUENTES: str = os.path.join(CARPETA_BASE, "recursos", "fuentes")
RUTA_SONIDOS: str = os.path.join(CARPETA_BASE, "recursos", "sonidos")
VOLUMEN_MUSICA: float = 0.45   # de 0 a 1; la tecla M la silencia
VOLUMEN_EFECTOS: float = 0.6   # el golpe de una mala decision y la campanita de una buena

# Ventana
TITULO: str = "Coraline"
ANCHO: int = 1280
ALTO: int = 720
FPS: int = 60
# True: abre en pantalla completa. F11 cambia mientras se juega.
PANTALLA_COMPLETA: bool = True

# Colores (R, G, B)
COLOR_FONDO: tuple = (18, 16, 32)
COLOR_TEXTO: tuple = (230, 225, 240)
COLOR_BOTON: tuple = (52, 48, 86)
COLOR_BOTON_SOBRE: tuple = (92, 80, 150)
COLOR_ACENTO: tuple = (220, 170, 60)
COLOR_TENUE: tuple = (140, 132, 165)
COLOR_PANEL: tuple = (30, 27, 52)
COLOR_FINAL_BUENO: tuple = (120, 200, 140)
COLOR_FINAL_MALO: tuple = (210, 80, 80)
COLOR_FINAL_AGRIDULCE: tuple = (170, 140, 200)

# Tamaños de letra
TAMANO_TITULO: int = 72
TAMANO_TEXTO: int = 28
TAMANO_OPCION: int = 24
TAMANO_PEQUENO: int = 20

# Animaciones
LETRAS_POR_SEGUNDO: int = 45      # velocidad de la máquina de escribir
DURACION_DESVANECER: float = 0.4  # segundos que dura el fundido entre nodos
DURACION_MENSAJE: float = 2.0     # segundos que se ve un aviso ("Partida guardada")

# Límites para que todo quepa en pantalla (los revisa el verificador)
MAXIMO_OPCIONES: int = 4
MAXIMO_LETRAS_TEXTO: int = 600

# True: solo se muestran las opciones de la ruta del libro.
SOLO_RUTA_CANONICA: bool = False
