"""FONDO DIBUJADO CON CODIGO: "TRATO HECHO": UNA LIBRETA PARA CONTAR PUERTAS.

La sala del estudio lluvioso (estudio_partes.py). Coraline le escondio el
raton de la computadora al papa: lo tiene en las manos y se aguanta la risa
("JI JI"). El papa busca por todo el escritorio (signos de pregunta) y, en
lugar de enojarse, le ofrece un trato: en su globo una libreta con un lapiz
y una puerta (ella cuenta puertas mientras el termina). Se usa en cap01_r17.

Lo que se mueve (ciclo de 7 s): las risitas y los signos de pregunta, luego el
globo de la libreta; la lluvia y el monitor.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, capa_vacia, pegar_con_contorno, mostrar
from interfaz.fondos import detalles_ramas
from interfaz.fondos import cocina_ramas
from interfaz.fondos import estudio_partes

RATON = (470, 200)
GLOBO = (548, 120)


def dibujar_raton(lienzo: pygame.Surface) -> None:

    capa = capa_vacia()
    pygame.draw.ellipse(capa, (220, 220, 214), (RATON[0] - 4, RATON[1] - 3, 8, 10))
    pygame.draw.line(capa, (60, 60, 64), RATON, (RATON[0] - 6, RATON[1] - 8))
    pegar_con_contorno(lienzo, capa)


def dibujar_libreta(lienzo: pygame.Surface, x: int, y: int) -> None:

    capa = capa_vacia()
    pygame.draw.rect(capa, (246, 240, 210), (x - 11, y - 7, 12, 15))
    for i in range(3):
        pygame.draw.line(capa, (170, 180, 210), (x - 9, y - 3 + i * 4), (x - 1, y - 3 + i * 4))
    pygame.draw.line(capa, (230, 180, 60), (x - 4, y + 6), (x + 2, y - 4), 2)
    pygame.draw.rect(capa, (150, 100, 70), (x + 4, y - 7, 8, 15))
    pygame.draw.rect(capa, (220, 180, 80), (x + 9, y, 1, 2))
    pegar_con_contorno(lienzo, capa)


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    tiempo = pygame.time.get_ticks() / 1000
    fase = tiempo % 7

    lienzo = pygame.Surface((ANCHO, ALTO))
    estudio_partes.dibujar_base(lienzo, tiempo)
    dibujar_raton(lienzo)

    if fase < 3.5:
        for i in range(2):
            brinco = int(abs(math.sin(tiempo * 6 + i)) * 3)
            detalles_ramas.letras(lienzo, "JI", 458 + i * 12, 176 - i * 6 - brinco, (250, 200, 210))
        for i in range(2):
            lado = -1 if i == 0 else 1
            detalles_ramas.letras(lienzo, "?", estudio_partes.CABEZA_PAPA[0] + lado * 14, 166 + int(math.sin(tiempo * 4 + i) * 2),
                                  (250, 240, 220), 2)
    else:
        cocina_ramas.globo_dibujo(lienzo, GLOBO, 28, 20, dibujar_libreta, estudio_partes.CABEZA_PAPA)

    mostrar(ventana, lienzo)
