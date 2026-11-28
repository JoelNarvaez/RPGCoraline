"""PARTES DE LA SALA DE LA TELE PARA LAS RAMAS DE LOS CAPITULOS 1 A 3.

Muchas ramas pasan en la sala de sala_tele.py, con la mama de tele_mama.py
(su taza de cafe) o con Coraline sola. Aqui esta lo que se repite:

- crear_sala(): la sala (ventana, sofa y tele) con la tele apagada o
  prendida, la mama (si se pide) y Coraline.
- taza_y_vapor(): la taza de cafe en la mano de la mama con su vapor.
- BOCA_MAMA: de donde salen los globos de la mama.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, COLOR_CONTORNO
from interfaz.fondos import personajes
from interfaz.fondos import sala_tele
from interfaz.fondos import tele_mama
from interfaz.fondos import partes_ramas

Y_PISO = sala_tele.Y_PISO
X_MAMA = tele_mama.X_MAMA
X_CORALINE = tele_mama.X_CORALINE
BOCA_MAMA = (X_MAMA - 8, Y_PISO + 10 - 124)
CABEZA_CORALINE = (X_CORALINE + 4, Y_PISO + 8 - 92)


def crear_sala(con_mama: bool, x_coraline: int = X_CORALINE, con_taza: bool = True,
               x_mama: int = X_MAMA, mama_mira_derecha: bool = False) -> pygame.Surface:

    lienzo = pygame.Surface((ANCHO, ALTO))
    sala_tele.dibujar_sala(lienzo)
    tele_mama.dibujar_pantalla_apagada(lienzo)

    if con_mama:
        personajes.dibujar_mama(lienzo, x_mama, Y_PISO + 10, mama_mira_derecha, 1)
        if con_taza:
            dibujar_taza(lienzo, personajes.manos_mama(x_mama, Y_PISO + 10, mama_mira_derecha, 1))

    if x_coraline:
        personajes.dibujar_coraline_chica(lienzo, x_coraline, Y_PISO + 8, True)

    partes_ramas.orillas(lienzo)

    return lienzo


def dibujar_taza(lienzo: pygame.Surface, donde: tuple) -> None:

    """TAZA DE CAFE BLANCA CON ASA (LA DE tele_mama.py)."""

    x, y = donde
    pygame.draw.rect(lienzo, COLOR_CONTORNO, (x - 5, y - 8, 10, 10))
    pygame.draw.rect(lienzo, (236, 232, 222), (x - 4, y - 7, 8, 8))
    pygame.draw.rect(lienzo, (110, 70, 44), (x - 3, y - 7, 6, 2))
    pygame.draw.circle(lienzo, COLOR_CONTORNO, (x + 5, y - 3), 3, 1)


def vapor(lienzo: pygame.Surface, tiempo: float) -> None:

    tele_mama.dibujar_vapor(lienzo, tiempo)


def manecillas(lienzo: pygame.Surface, centro: tuple, radio: int, tiempo: float, rapido: float) -> None:

    """UN RELOJ REDONDO DE PARED CON MANECILLAS QUE GIRAN (rapido = CUANTO CORRE EL TIEMPO)."""

    pygame.draw.circle(lienzo, (110, 80, 60), centro, radio + 2)
    pygame.draw.circle(lienzo, (240, 234, 220), centro, radio)
    for velocidad, largo in [(rapido, radio - 2), (rapido / 12, radio - 5)]:
        angulo = tiempo * velocidad - math.pi / 2
        pygame.draw.line(lienzo, (40, 30, 30), centro, (centro[0] + int(math.cos(angulo) * largo),
                                                        centro[1] + int(math.sin(angulo) * largo)))
