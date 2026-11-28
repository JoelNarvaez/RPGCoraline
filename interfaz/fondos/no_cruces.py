"""FONDO DIBUJADO CON CODIGO: "NO CRUCES LA PUERTA".

El atico del anciano (atico_partes.py). El circo no esta listo y los ratones
se ponen nerviosos con extranos: se esconden en la caja y solo asoman la
nariz. El anciano repite el mensaje muy despacio: en su globo, una puerta
pequena con una X roja enorme. Se usa en cap02_r02.

Lo que se mueve: los ratones que se asoman y se esconden por turnos, la X
que late en el globo, el foco y los ojos del anciano.
"""

import math

import pygame

from interfaz.fondos.pintura import capa_vacia, pegar_con_contorno, mostrar
from interfaz.fondos import atico_ratones
from interfaz.fondos import detalles_ramas
from interfaz.fondos import cocina_ramas
from interfaz.fondos import atico_partes

CAJA = atico_partes.CAJA
GLOBO = (470, 120)


def dibujar_puerta_tachada(lienzo: pygame.Surface, x: int, y: int) -> None:

    capa = capa_vacia()
    pygame.draw.rect(capa, (120, 90, 70), (x - 5, y - 7, 10, 14))
    pygame.draw.rect(capa, (220, 180, 80), (x + 2, y, 1, 2))
    pegar_con_contorno(lienzo, capa)
    pygame.draw.line(lienzo, detalles_ramas.COLOR_ENOJO, (x - 9, y - 9), (x + 9, y + 9), 2)
    pygame.draw.line(lienzo, detalles_ramas.COLOR_ENOJO, (x + 9, y - 9), (x - 9, y + 9), 2)


def dibujar_narices(lienzo: pygame.Surface, tiempo: float) -> None:

    for i in range(3):
        if math.sin(tiempo * 1.5 + i * 2.1) > 0.3:
            x = CAJA.x + 10 + i * 14
            atico_ratones.dibujar_raton(lienzo, x, CAJA.y + 2, i % 2 == 0)


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = atico_partes.nuevo_lienzo()
    atico_partes.dibujar_base(lienzo, tiempo)
    dibujar_narices(lienzo, tiempo)

    temblor = 1 if math.sin(tiempo * 6) > 0 else 0
    cocina_ramas.globo_dibujo(lienzo, (GLOBO[0], GLOBO[1] - temblor), 22, 22, dibujar_puerta_tachada, atico_partes.BOCA_ANCIANO)

    mostrar(ventana, lienzo)
