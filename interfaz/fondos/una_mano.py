"""FONDO DIBUJADO CON CODIGO: "TAMBIEN HAY UNA MANO... PERO NO SABE DE QUIEN".

El atico del anciano (atico_partes.py). El anciano silbo y un raton se le
trepo al hombro; le acerca el bigote y escucha (ondas chiquitas del raton a
su oreja). Frunce el ceño. En su nube aparece una mano palida de dedos muy
largos, con un signo de pregunta: no sabe de quien es. Se usa en cap02_r14.

Lo que se mueve: el raton del hombro que chilla (ondas), los dedos de la mano
de la nube que se doblan despacio, el foco y los ojos del anciano.
"""

import math

import pygame

from interfaz.fondos.pintura import mostrar
from interfaz.fondos import atico_ratones
from interfaz.fondos import detalles_ramas
from interfaz.fondos import atico_partes

HOMBRO = atico_partes.HOMBRO
NUBE = pygame.Rect(430, 92, 64, 46)


def dibujar_mano(lienzo: pygame.Surface, tiempo: float) -> None:

    x, y = NUBE.centerx - 4, NUBE.centery + 8
    palido = (226, 220, 214)
    pygame.draw.ellipse(lienzo, palido, (x - 6, y - 4, 12, 10))
    for i in range(4):
        dobla = int(math.sin(tiempo * 2 + i) * 2)
        pygame.draw.line(lienzo, palido, (x - 5 + i * 3, y - 3), (x - 6 + i * 3 + dobla, y - 16 + abs(i - 1.5) * 2), 2)
        lienzo.set_at((x - 6 + i * 3 + dobla, int(y - 17 + abs(i - 1.5) * 2)), (200, 40, 50))
    pygame.draw.line(lienzo, palido, (x + 5, y), (x + 10, y - 4), 2)
    detalles_ramas.letras(lienzo, "?", NUBE.right - 16, NUBE.y + 8, (120, 80, 110), 2)


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = atico_partes.nuevo_lienzo()
    atico_partes.dibujar_base(lienzo, tiempo)

    atico_ratones.dibujar_raton(lienzo, HOMBRO[0], HOMBRO[1], False)
    detalles_ramas.ondas(lienzo, (HOMBRO[0] - 6, HOMBRO[1] - 6), tiempo * 2, (240, 230, 220), False, 2, 0.7)

    detalles_ramas.nube(lienzo, NUBE, (atico_partes.BOCA_ANCIANO[0] - 6, atico_partes.BOCA_ANCIANO[1] - 10))
    dibujar_mano(lienzo, tiempo)

    mostrar(ventana, lienzo)
