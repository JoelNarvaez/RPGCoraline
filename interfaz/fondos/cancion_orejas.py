"""FONDO DIBUJADO CON CODIGO: CORALINE SE TAPA LAS OREJAS Y CANTA.

El atico del otro mundo (atico_voz.py). Aunque se tape las orejas, la voz
se oye igual, como si estuviera dentro de su cabeza (los hilos de susurro le
llegan de todos modos). Coraline canta lo primero que se le ocurre: de su
boca salen notitas de colores que empujan a los susurros grises. Se usa en
cap10_r07.

Lo que se mueve: las notitas de colores que suben, los susurros que llegan,
los ojos rojos y la neblina.
"""

import math

import pygame

from interfaz.fondos.pintura import mostrar
from interfaz.fondos import atico_otro
from interfaz.fondos import atico_voz

X_CORALINE = atico_voz.X_CORALINE
Y_PISO = atico_voz.Y_PISO
BOCA = (X_CORALINE + 12, Y_PISO - 62)
COLORES = [(250, 200, 80), (120, 200, 240), (240, 130, 170), (150, 220, 140)]

CAPAS = {}


def crear_fijo() -> pygame.Surface:

    lienzo = atico_voz.crear_fijo()

    return lienzo


def dibujar_notas(lienzo: pygame.Surface, tiempo: float) -> None:

    for i in range(5):
        fase = (tiempo * 0.5 + i / 5) % 1
        x = BOCA[0] + 6 + int(fase * 70)
        y = BOCA[1] - int(fase * 60) + int(math.sin(fase * 10 + i) * 5)
        color = COLORES[i % len(COLORES)]
        pygame.draw.rect(lienzo, color, (x, y, 3, 3))
        pygame.draw.line(lienzo, color, (x + 2, y), (x + 2, y - 6))
        if i % 2:
            pygame.draw.line(lienzo, color, (x + 2, y - 6), (x + 5, y - 4))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    atico_otro.dibujar_luz_trampilla(lienzo, tiempo)
    atico_otro.dibujar_ojos_rojos(lienzo, tiempo, atico_voz.OJOS)
    atico_voz.dibujar_susurros(lienzo, tiempo)
    atico_voz.dibujar_boca(lienzo, tiempo)
    dibujar_notas(lienzo, tiempo)
    atico_otro.dibujar_neblina(lienzo, tiempo)

    mostrar(ventana, lienzo)
