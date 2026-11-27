"""FONDO DIBUJADO CON CODIGO: UN CORAZONCITO EN EL VAHO.

El mismo espejo de cerca de vaho_espejo.py. En lo poco que queda de vaho
aparece, muy debil, un corazoncito dibujado con un dedo desde el otro lado
del vidrio, y luego se borra tambien. Abajo, en el reflejo, se ve la sombra
de Coraline secandose los ojos (una lagrimita). Se usa en cap05_r25.

Lo que se mueve: el corazon se dibuja trazo por trazo, se queda un momento
y se desvanece (ciclo de 8 s); la lagrimita resbala por el vidrio.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, orillas_oscuras, mostrar
from interfaz.fondos import vaho_espejo

VIDRIO = vaho_espejo.VIDRIO
VAHO = pygame.Rect(VIDRIO.x + 40, 120, VIDRIO.width - 80, 90)

CAPAS = {}


def puntos_corazon(cx: int, cy: int, tamano: float) -> list:

    """LOS PUNTOS DE LA ORILLA DE UN CORAZON (LA CURVA CLASICA), EN ORDEN."""

    puntos = []

    for i in range(41):
        t = i / 40 * math.pi * 2
        x = 16 * math.sin(t) ** 3
        y = 13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)
        puntos.append((cx + int(x * tamano), cy - int(y * tamano)))

    return puntos


def crear_fijo() -> pygame.Surface:

    lienzo = vaho_espejo.crear_vidrio_cerca()

    # LA SOMBRA DE CORALINE EN EL REFLEJO, ABAJO DEL VIDRIO
    capa = pygame.Surface((ANCHO, ALTO), pygame.SRCALPHA)
    pygame.draw.ellipse(capa, (20, 26, 60, 70), (VIDRIO.centerx - 34, VIDRIO.bottom - 110, 68, 70))
    pygame.draw.rect(capa, (20, 26, 60, 70), (VIDRIO.centerx - 46, VIDRIO.bottom - 50, 92, 50), border_radius=20)
    lienzo.blit(capa, (0, 0))

    orillas_oscuras(lienzo)

    return lienzo


def dibujar_corazon(lienzo: pygame.Surface, tiempo: float) -> None:

    """EL CORAZON SE DIBUJA TRAZO POR TRAZO, SE QUEDA Y SE BORRA."""

    fase = tiempo % 8

    if fase > 7:
        return

    puntos = puntos_corazon(VAHO.centerx, VAHO.centery + 4, 1.6)
    trazo = min(int(fase / 2 * len(puntos)), len(puntos))
    alfa = 255 if fase < 5 else int(255 * (7 - fase) / 2)

    if trazo < 2:
        return

    capa = pygame.Surface((ANCHO, ALTO), pygame.SRCALPHA)
    pygame.draw.lines(capa, (60, 74, 96, 255), False, puntos[:trazo], 4)
    capa.set_alpha(alfa)
    lienzo.blit(capa, (0, 0))


def dibujar_lagrimita(lienzo: pygame.Surface, tiempo: float) -> None:

    """UNA GOTITA QUE RESBALA POR EL VIDRIO, A LA ALTURA DE LA CARA DEL REFLEJO."""

    fase = (tiempo * 0.3) % 1
    x = VIDRIO.centerx + 14
    y = VIDRIO.bottom - 100 + int(fase * 50)

    pygame.draw.circle(lienzo, (170, 200, 240), (x, y), 3)
    pygame.draw.line(lienzo, (120, 150, 190), (x, VIDRIO.bottom - 100), (x, y - 3))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    fuerza = 0.7 if tiempo % 8 < 6 else 0.7 * (8 - tiempo % 8) / 2
    vaho_espejo.dibujar_vaho(lienzo, VAHO, tiempo, fuerza)
    dibujar_corazon(lienzo, tiempo)
    dibujar_lagrimita(lienzo, tiempo)
    vaho_espejo.destello(lienzo, tiempo)

    mostrar(ventana, lienzo)
