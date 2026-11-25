"""FONDO DIBUJADO CON CODIGO: LA MAMA APAGA LA TELE.

La misma sala de sala_tele.py, pero la tele ya esta apagada (solo queda un
reflejo en la pantalla gris). La mama esta junto a ella con su taza de cafe y
Coraline la mira desde el otro lado. Se usa en cap01_r09 y cap01_r10.

Lo que se mueve: el vapor del cafe y un puntito de luz que se apaga despacio
en el centro de la pantalla, como en las teles viejas.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO
from interfaz.fondos.pintura import COLOR_CONTORNO
from interfaz.fondos.pintura import orillas_oscuras, mostrar
from interfaz.fondos import sala_tele
from interfaz.fondos import personajes

Y_PISO = sala_tele.Y_PISO
PANTALLA = sala_tele.PANTALLA

X_MAMA = 534
X_CORALINE = 466

CAPAS = {}


def dibujar_pantalla_apagada(lienzo: pygame.Surface) -> None:

    """PANTALLA GRIS VERDOSA CON UN REFLEJO EN DIAGONAL."""

    pygame.draw.rect(lienzo, (44, 52, 52), PANTALLA, border_radius=3)
    pygame.draw.line(lienzo, (80, 92, 92), (PANTALLA.x + 4, PANTALLA.y + 10), (PANTALLA.x + 12, PANTALLA.y + 3), 2)
    pygame.draw.line(lienzo, (66, 76, 76), (PANTALLA.x + 4, PANTALLA.y + 16), (PANTALLA.x + 18, PANTALLA.y + 3))


def taza() -> tuple:

    """DONDE QUEDA LA TAZA: EN LA MANO DE LA MAMA (MIRA A LA IZQUIERDA, HACIA CORALINE)."""

    return personajes.manos_mama(X_MAMA, Y_PISO + 10, False, 1)


def crear_fijo() -> pygame.Surface:

    lienzo = pygame.Surface((ANCHO, ALTO))

    sala_tele.dibujar_sala(lienzo)
    dibujar_pantalla_apagada(lienzo)

    personajes.dibujar_mama(lienzo, X_MAMA, Y_PISO + 10, False, 1)
    personajes.dibujar_coraline_chica(lienzo, X_CORALINE, Y_PISO + 8, True)

    # TAZA DE CAFE BLANCA CON ASA
    x, y = taza()
    pygame.draw.rect(lienzo, COLOR_CONTORNO, (x - 5, y - 8, 10, 10))
    pygame.draw.rect(lienzo, (236, 232, 222), (x - 4, y - 7, 8, 8))
    pygame.draw.rect(lienzo, (110, 70, 44), (x - 3, y - 7, 6, 2))
    pygame.draw.circle(lienzo, COLOR_CONTORNO, (x + 5, y - 3), 3, 1)

    orillas_oscuras(lienzo)

    return lienzo


# --------------------------------------------------
# LO QUE SE MUEVE
# --------------------------------------------------

def dibujar_vapor(lienzo: pygame.Surface, tiempo: float) -> None:

    """TRES HILITOS DE VAPOR QUE SUBEN DE LA TAZA Y SE DESVANECEN."""

    x, y = taza()

    for i in range(3):

        avance = (tiempo * 0.6 + i / 3) % 1
        alto = int(avance * 22)
        vaiven = int(math.sin(tiempo * 3 + i * 2) * 2)
        color = (210, 220, 220) if avance < 0.6 else (150, 170, 170)

        lienzo.set_at((x - 2 + i * 2 + vaiven, y - 10 - alto), color)
        lienzo.set_at((x - 2 + i * 2 + vaiven, y - 11 - alto), color)


def dibujar_puntito(lienzo: pygame.Surface, tiempo: float) -> None:

    """EL PUNTITO BLANCO QUE QUEDA EN UNA TELE VIEJA RECIEN APAGADA; SE APAGA EN 2 SEGUNDOS Y SE REPITE CADA 6."""

    fase = tiempo % 6

    if fase < 2:
        luz = int(255 * (1 - fase / 2))
        pygame.draw.circle(lienzo, (luz, luz, luz), PANTALLA.center, 1 + int(2 * (1 - fase / 2)))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    dibujar_puntito(lienzo, tiempo)
    dibujar_vapor(lienzo, tiempo)

    mostrar(ventana, lienzo)
