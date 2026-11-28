"""FONDO DIBUJADO CON CODIGO: EL CIRCO DE RATONES TODAVIA NO ESTA LISTO.

El atico del anciano (atico_partes.py). Sobre la caja del circo ensayan los
ratones, y se nota que no estan listos: uno toca una trompetita y le salen
notas chuecas (de colores y en zigzag), y otros dos se jalan un pedazo de
queso, cada uno para su lado. Se usa en cap01_r03.

Lo que se mueve: las notas chuecas que suben temblando, el jaloneo del
queso (van y vienen), el foco y los ojos del anciano.
"""

import math

import pygame

from interfaz.fondos.pintura import mostrar
from interfaz.fondos import atico_ratones
from interfaz.fondos import atico_partes

CAJA = atico_partes.CAJA


def dibujar_trompetista(lienzo: pygame.Surface, tiempo: float) -> None:

    x, y = CAJA.x + 10, CAJA.y
    atico_ratones.dibujar_raton(lienzo, x, y, True)
    pygame.draw.line(lienzo, (230, 190, 60), (x + 7, y - 4), (x + 13, y - 6))
    pygame.draw.polygon(lienzo, (230, 190, 60), [(x + 13, y - 8), (x + 16, y - 10), (x + 16, y - 3), (x + 13, y - 5)])

    for i in range(3):
        fase = (tiempo * 0.6 + i / 3) % 1
        nx = x + 18 + int(fase * 20) + (int(tiempo * 12 + i) % 3 - 1) * 2
        ny = y - 10 - int(fase * 30)
        color = [(250, 120, 120), (120, 200, 250), (250, 220, 90)][i]
        pygame.draw.rect(lienzo, color, (nx, ny, 2, 2))
        pygame.draw.line(lienzo, color, (nx + 1, ny), (nx + 3, ny - 4))


def dibujar_queso(lienzo: pygame.Surface, tiempo: float) -> None:

    jalon = int(math.sin(tiempo * 5) * 3)
    x, y = CAJA.x + 34 + jalon, CAJA.y
    pygame.draw.polygon(lienzo, (250, 210, 80), [(x - 4, y - 2), (x + 4, y - 2), (x, y - 7)])
    lienzo.set_at((x, y - 4), (210, 170, 50))
    atico_ratones.dibujar_raton(lienzo, x - 9, y, True)
    atico_ratones.dibujar_raton(lienzo, x + 9, y, False)


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = atico_partes.nuevo_lienzo()
    atico_partes.dibujar_base(lienzo, tiempo)
    dibujar_trompetista(lienzo, tiempo)
    dibujar_queso(lienzo, tiempo)

    mostrar(ventana, lienzo)
