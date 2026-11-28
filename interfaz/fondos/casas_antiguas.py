"""FONDO DIBUJADO CON CODIGO: LOS FANTASMAS RECUERDAN SUS CASAS DE OTROS TIEMPOS.

El hueco de hueco_espejo.py visto de cerca (al doble). Cada fantasma, a su
turno, recuerda en una nube palida: el nino de la capa, una calle empedrada
con un caballo y un farol; la nina de la cofia, una casa con velas en las
ventanas; el pequeno, solo una silueta sin cara que canta. Se usa en
cap07_r12.

Lo que se mueve: las nubes se turnan (4 s cada una) y el que recuerda brilla
mas; el caballo trota, las velas titilan y las notitas suben.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, mezclar
from interfaz.fondos.pintura import mostrar
from interfaz.fondos import hueco_espejo
from interfaz.fondos import personajes
from interfaz.fondos import detalles_ramas
from interfaz.fondos import partes_ramas

Y_PISO = hueco_espejo.Y_PISO
X_CORALINE = 500
FANTASMAS = [("capa", 550, 190), ("cofia", 582, 196), ("pequeno", 466, 216)]
NUBE = pygame.Rect(498, 130, 92, 50)
RECUERDO = pygame.Rect(0, 0, 62, 30)            # lo que se ve dentro de la nube
ACERCAMIENTO = (280, 135)

COLOR_NUBE = (214, 224, 244)
SEPIA_OSCURO = (90, 80, 96)
SEPIA = (150, 140, 156)
SEPIA_CLARO = (196, 190, 204)

CAPAS = {}


def crear_fijo() -> pygame.Surface:

    lienzo = pygame.Surface((ANCHO, ALTO))

    hueco_espejo.dibujar_hueco(lienzo, 0.35)

    for quien, x, y in FANTASMAS:
        detalles_ramas.luz(lienzo, (x, y + 34), 40, (190, 206, 246), 30)

    personajes.dibujar_coraline_chica(lienzo, X_CORALINE, Y_PISO, True)

    return lienzo


def recuerdo_calle(tiempo: float) -> pygame.Surface:

    """CALLE EMPEDRADA CON UN FAROL Y UN CABALLO QUE CRUZA TROTANDO."""

    dibujo = pygame.Surface(RECUERDO.size)
    dibujo.fill(SEPIA_CLARO)
    pygame.draw.rect(dibujo, SEPIA, (0, 22, RECUERDO.width, 8))
    for x in range(0, RECUERDO.width, 5):
        pygame.draw.line(dibujo, SEPIA_OSCURO, (x, 24 + (x // 5) % 2 * 3), (x + 3, 24 + (x // 5) % 2 * 3))

    # FAROL CON SU LUZ
    pygame.draw.line(dibujo, SEPIA_OSCURO, (12, 22), (12, 6))
    pygame.draw.rect(dibujo, (240, 214, 150), (10, 3, 5, 5))

    # EL CABALLO: CUERPO, CUELLO, CABEZA Y PATAS QUE SE MUEVEN
    x = int((tiempo * 14) % (RECUERDO.width + 30)) - 20
    paso = int(tiempo * 8) % 2
    pygame.draw.ellipse(dibujo, SEPIA_OSCURO, (x, 12, 14, 7))
    pygame.draw.line(dibujo, SEPIA_OSCURO, (x + 12, 14), (x + 16, 8), 3)
    pygame.draw.rect(dibujo, SEPIA_OSCURO, (x + 15, 7, 5, 3))
    pygame.draw.line(dibujo, SEPIA_OSCURO, (x, 14), (x - 3, 17))
    for i, px in enumerate([x + 2, x + 5, x + 9, x + 12]):
        abre = 1 if (i + paso) % 2 else -1
        pygame.draw.line(dibujo, SEPIA_OSCURO, (px, 18), (px + abre, 22))

    return dibujo


def recuerdo_velas(tiempo: float) -> pygame.Surface:

    """UNA CASA DE NOCHE CON VELAS EN LUGAR DE FOCOS EN LAS VENTANAS."""

    dibujo = pygame.Surface(RECUERDO.size)
    dibujo.fill(SEPIA_OSCURO)
    pygame.draw.polygon(dibujo, SEPIA, [(12, 30), (12, 10), (31, 0), (50, 10), (50, 30)])
    pygame.draw.polygon(dibujo, SEPIA_CLARO, [(8, 11), (31, -1), (54, 11), (31, 2)])

    for i, (x, y) in enumerate([(18, 14), (38, 14), (18, 23), (38, 23)]):
        pygame.draw.rect(dibujo, (60, 50, 50), (x, y, 7, 6))
        alto = 2 + int((math.sin(tiempo * 9 + i * 2) + 1) * 0.8)
        pygame.draw.rect(dibujo, (250, 220, 140), (x + 3, y + 3, 1, 2))
        pygame.draw.rect(dibujo, (255, 190, 90), (x + 3, y + 3 - alto, 1, alto))

    return dibujo


def recuerdo_cancion(tiempo: float) -> pygame.Surface:

    """UNA SILUETA DE MAMA, SIN CARA (YA NADIE SE ACUERDA), CON NOTITAS QUE SUBEN."""

    dibujo = pygame.Surface(RECUERDO.size)
    dibujo.fill(SEPIA_CLARO)
    x = 22
    pygame.draw.circle(dibujo, SEPIA, (x, 9), 5)
    pygame.draw.polygon(dibujo, SEPIA, [(x - 4, 13), (x + 4, 13), (x + 9, 30), (x - 9, 30)])
    pygame.draw.ellipse(dibujo, SEPIA_CLARO, (x - 3, 6, 6, 6))           # la cara: un hueco claro

    for i in range(3):
        fase = (tiempo * 0.5 + i / 3) % 1
        nx = x + 10 + int(fase * 24)
        ny = 22 - int(fase * 20)
        color = mezclar(SEPIA_OSCURO, SEPIA_CLARO, fase)
        pygame.draw.rect(dibujo, color, (nx, ny, 2, 2))
        pygame.draw.line(dibujo, color, (nx + 1, ny), (nx + 1, ny - 4))

    return dibujo


def dibujar_recuerdo(lienzo: pygame.Surface, cual: int, tiempo: float) -> None:

    quien, x, y = FANTASMAS[cual]
    cabeza = (x, y + (36 if quien == "pequeno" else 10))

    detalles_ramas.nube(lienzo, NUBE, cabeza, COLOR_NUBE)

    if cual == 0:
        dibujo = recuerdo_calle(tiempo)
    elif cual == 1:
        dibujo = recuerdo_velas(tiempo)
    else:
        dibujo = recuerdo_cancion(tiempo)

    # EL RECUERDO SE VE COMO FOTO VIEJA: OVALADO Y CON LA ORILLA FUNDIDA EN LA NUBE
    mascara = pygame.Surface(RECUERDO.size, pygame.SRCALPHA)
    pygame.draw.ellipse(mascara, (255, 255, 255, 255), mascara.get_rect())
    foto = dibujo.convert_alpha()
    foto.blit(mascara, (0, 0), special_flags=pygame.BLEND_RGBA_MIN)

    lienzo.blit(foto, (NUBE.centerx - RECUERDO.width // 2, NUBE.centery - RECUERDO.height // 2 - 2))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000
    turno = int(tiempo / 4) % 3

    lienzo = CAPAS["fijo"].copy()

    for i in range(len(FANTASMAS)):
        quien, x, y = FANTASMAS[i]
        alfa = 200 if i == turno else 90
        hueco_espejo.dibujar_fantasma(lienzo, quien, x, y, tiempo, alfa)

    dibujar_recuerdo(lienzo, turno, tiempo)

    mostrar(ventana, partes_ramas.acercar(lienzo, ACERCAMIENTO[0], ACERCAMIENTO[1]))
