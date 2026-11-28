"""FONDO DIBUJADO CON CODIGO: "LA PUERTA", REPITE EL... PERO DETRAS SOLO HAY LADRILLOS.

El atico del anciano (atico_partes.py). Coraline piensa en la puerta del
salon: en su nube, la puertita abierta con la pared de ladrillos detras.
No tiene sentido: detras no hay nada. Le salen signos de pregunta. Los
ratones siguen yendo y viniendo sobre la caja. Se usa en cap02_r13.

Lo que se mueve: la puerta de la nube que se abre y se cierra, los signos de
pregunta que brincan, los ratones, el foco y los ojos del anciano.
"""

import math

import pygame

from interfaz.fondos.pintura import capa_vacia, pegar_con_contorno, mostrar
from interfaz.fondos import atico_ratones
from interfaz.fondos import detalles_ramas
from interfaz.fondos import atico_partes

NUBE = pygame.Rect(410, 140, 60, 44)


def dibujar_puerta(lienzo: pygame.Surface, tiempo: float) -> None:

    detalles_ramas.nube(lienzo, NUBE, atico_partes.CABEZA_CORALINE)
    x, y = NUBE.centerx, NUBE.centery
    hueco = pygame.Rect(x - 7, y - 10, 14, 18)
    for fila in range(4):
        for col in range(3):
            pygame.draw.rect(lienzo, (180, 70, 60), (hueco.x + col * 5 + (fila % 2) * 2, hueco.y + fila * 4 + 1, 4, 3))

    abre = (math.sin(tiempo * 1.5) + 1) / 2
    ancho = 2 + int((1 - abre) * 12)
    capa = capa_vacia()
    pygame.draw.rect(capa, (110, 150, 150), (hueco.right - ancho, hueco.y, ancho, hueco.height))
    pegar_con_contorno(lienzo, capa)


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = atico_partes.nuevo_lienzo()
    atico_partes.dibujar_base(lienzo, tiempo)
    atico_ratones.dibujar_ratones(lienzo, tiempo)
    dibujar_puerta(lienzo, tiempo)

    for i in range(2):
        brinco = int(abs(math.sin(tiempo * 4 + i)) * 3)
        detalles_ramas.letras(lienzo, "?", NUBE.right + 4 + i * 10, NUBE.y + 6 - brinco, (250, 240, 220), 2)

    mostrar(ventana, lienzo)
