"""FONDO DIBUJADO CON CODIGO: LA LLAVE HELADA ENTRE LOS DEDOS. DEL OTRO LADO, NADA... TODAVIA.

El salon de la puerta pequena (salon_partes.py). Coraline cerro la puerta con
el corazon golpeandole el pecho y se sento en el piso, frente a ella. Le da
vueltas a la llave helada (le salen cristalitos de escarcha). La puerta esta
cerrada y quieta... pero por debajo, de vez en cuando, pasa una sombrita. Se
usa en cap03_r03.

Lo que se mueve: la llave que gira entre sus dedos con escarcha, el corazon
que late, la sombra que pasa por debajo de la puerta cada 6 s y el polvo.
"""

import math

import pygame

from interfaz.fondos.pintura import mostrar
from interfaz.fondos import salon_puerta
from interfaz.fondos import detalles_ramas
from interfaz.fondos import partes_ramas
from interfaz.fondos import salon_partes

Y_PISO = salon_partes.Y_PISO
PUERTA = salon_partes.PUERTA
X_CORALINE = 430
MANO = (X_CORALINE + 18, Y_PISO - 22)

CAPAS = {}


def crear_fijo() -> pygame.Surface:

    lienzo = salon_partes.crear_salon(30)
    partes_ramas.coraline_sentada(lienzo, X_CORALINE, Y_PISO, False)

    return lienzo


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()
    salon_puerta.dibujar_polvo(lienzo, tiempo)

    # LA LLAVE GIRA: A VECES SE VE DE FRENTE, A VECES DE LADO
    if int(tiempo * 2) % 2 == 0:
        salon_partes.dibujar_llave(lienzo, MANO[0], MANO[1])
    else:
        pygame.draw.line(lienzo, (30, 26, 34), (MANO[0] - 2, MANO[1]), (MANO[0] + 10, MANO[1]), 2)
    partes_ramas.chispas(lienzo, (MANO[0] + 5, MANO[1]), 10, tiempo, (220, 240, 255), 6)

    late = 1 if math.sin(tiempo * 9) > 0 else 2
    detalles_ramas.corazon(lienzo, X_CORALINE - 16, Y_PISO - 70, (230, 60, 90), late)

    if tiempo % 6 < 1.5:
        x = PUERTA.x + int((tiempo % 6) / 1.5 * PUERTA.width)
        pygame.draw.rect(lienzo, (6, 6, 10), (x - 6, PUERTA.bottom - 2, 12, 2))

    mostrar(ventana, lienzo)
