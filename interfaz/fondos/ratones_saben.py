"""FONDO DIBUJADO CON CODIGO: LOS RATONES SABEN COSAS (COMO CUANDO VA A LLOVER).

El atico del anciano (atico_partes.py). El anciano se rasca el bigote
(rayitas junto a su cara) y explica: en su nube, un raton mirando una nube
de lluvia (los ratones saben cuando va a llover), y despues la puerta
tachada (y le dijeron que no la cruce). Luego se queda mirandola, esperando
que entienda. Se usa en cap02_r12.

Lo que se mueve (ciclo de 7 s): la lluvia de la nubecita, el cambio a la
puerta tachada, el rascado y los ojos del anciano.
"""

import math

import pygame

from interfaz.fondos.pintura import capa_vacia, pegar_con_contorno, mostrar
from interfaz.fondos import atico_ratones
from interfaz.fondos import detalles_ramas
from interfaz.fondos import no_cruces
from interfaz.fondos import atico_partes

NUBE = pygame.Rect(436, 92, 64, 44)


def dibujar_raton_lluvia(lienzo: pygame.Surface, tiempo: float) -> None:

    x, y = NUBE.centerx, NUBE.centery
    capa = capa_vacia()
    for dx, r in [(-4, 4), (2, 5), (8, 4)]:
        pygame.draw.circle(capa, (140, 150, 170), (x + dx, y - 8), r)
    pegar_con_contorno(lienzo, capa)
    for i in range(3):
        gota = int((tiempo * 20 + i * 4) % 8)
        pygame.draw.line(lienzo, (110, 160, 220), (x - 2 + i * 4, y - 2 + gota), (x - 2 + i * 4, y + gota))
    atico_ratones.dibujar_raton(lienzo, x - 12, y + 12, True)


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = atico_partes.nuevo_lienzo()
    atico_partes.dibujar_base(lienzo, tiempo)
    atico_ratones.dibujar_ratones(lienzo, tiempo)

    detalles_ramas.nube(lienzo, NUBE, (atico_partes.BOCA_ANCIANO[0] - 6, atico_partes.BOCA_ANCIANO[1] - 10))
    if tiempo % 7 < 4:
        dibujar_raton_lluvia(lienzo, tiempo)
    else:
        no_cruces.dibujar_puerta_tachada(lienzo, NUBE.centerx, NUBE.centery)

    # SE RASCA EL BIGOTE
    if math.sin(tiempo * 7) > 0:
        x, y = atico_partes.BOCA_ANCIANO
        pygame.draw.line(lienzo, (240, 230, 210), (x + 14, y - 2), (x + 18, y - 4))
        pygame.draw.line(lienzo, (240, 230, 210), (x + 14, y + 2), (x + 18, y + 2))

    mostrar(ventana, lienzo)
