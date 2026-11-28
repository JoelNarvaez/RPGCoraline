"""FONDO DIBUJADO CON CODIGO: SOLO UNA PARED... Y LA MAMA SE LLEVA LA LLAVE.

El salon con la puerta abierta a los ladrillos (ladrillos_partes.py). La
mama aparece con cara de "te cache": en su globo, la casa partida en dos
con una pared de ladrillos en medio (cuando dividieron la casa, taparon el
paso). Le quita la llave a Coraline y, al rato, la llave ya esta otra vez colgada
en el marco de la cocina, bien alto. Se usa en cap01_r20.

Lo que se mueve (ciclo de 7 s): el globo, la llave en las manos de la mama
y el destello de la llave ya colgada; el polvo del salon.
"""

import math

import pygame

from interfaz.fondos.pintura import capa_vacia, pegar_con_contorno, mostrar
from interfaz.fondos import personajes
from interfaz.fondos import salon_puerta
from interfaz.fondos import cocina_ramas
from interfaz.fondos import ladrillos_partes

LLAVE = ladrillos_partes.LLAVE
MANOS = personajes.manos_mama(ladrillos_partes.X_MAMA, ladrillos_partes.Y_PISO + 4, False, 1)
GLOBO = (520, 110)

CAPAS = {}


def dibujar_casa_partida(lienzo: pygame.Surface, x: int, y: int) -> None:

    capa = capa_vacia()
    pygame.draw.rect(capa, (226, 150, 170), (x - 11, y - 4, 22, 12))
    pygame.draw.polygon(capa, (110, 60, 80), [(x - 13, y - 4), (x, y - 12), (x + 13, y - 4)])
    pegar_con_contorno(lienzo, capa)
    for i in range(3):
        pygame.draw.rect(lienzo, (180, 70, 60), (x - 2, y - 3 + i * 4, 4, 3))


def dibujar_llave(lienzo: pygame.Surface, donde: tuple) -> None:

    x, y = donde
    pygame.draw.circle(lienzo, (30, 26, 34), (x, y), 3, 1)
    pygame.draw.line(lienzo, (30, 26, 34), (x, y + 3), (x, y + 12))
    pygame.draw.line(lienzo, (30, 26, 34), (x, y + 10), (x + 3, y + 10))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = ladrillos_partes.crear_salon()

    tiempo = pygame.time.get_ticks() / 1000
    fase = tiempo % 7

    lienzo = CAPAS["fijo"].copy()
    salon_puerta.dibujar_polvo(lienzo, tiempo)

    if fase < 3:
        cocina_ramas.globo_dibujo(lienzo, GLOBO, 30, 22, dibujar_casa_partida, ladrillos_partes.BOCA_MAMA)
        dibujar_llave(lienzo, (MANOS[0], MANOS[1] - 12))
    elif fase < 5:
        # LA LLAVE EN SUS MANOS, BRILLANDO
        dibujar_llave(lienzo, (MANOS[0], MANOS[1] - 12))
        if math.sin(tiempo * 5) > 0.3:
            pygame.draw.circle(lienzo, (255, 250, 220), (MANOS[0] + 2, MANOS[1] - 14), 1)
    else:
        # YA LA VOLVIO A COLGAR EN EL MARCO, BIEN ALTO
        dibujar_llave(lienzo, LLAVE)
        if math.sin(tiempo * 5) > 0.3:
            salon_puerta.dibujar_destello_llave(lienzo, tiempo)

    mostrar(ventana, lienzo)
