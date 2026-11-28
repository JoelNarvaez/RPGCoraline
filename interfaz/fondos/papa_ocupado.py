"""FONDO DIBUJADO CON CODIGO: PAPA ESTA OCUPADO (Y MAMA TECLEA EN EL OTRO CUARTO).

La sala del estudio lluvioso (estudio_partes.py). El papa ni voltea: en su
globo, un calendario con la hoja de HOY marcada en rojo (tiene que entregar
un trabajo hoy) y despues una luna con un plato (si lo interrumpen, cenan a
medianoche). Desde la izquierda llega el "TAC TAC" del teclado de la mama.
La lluvia golpea la ventana sin parar. Se usa en cap01_r04.

Lo que se mueve: la lluvia y el monitor, el globo que cambia (ciclo de 6 s) y
el tecleo que va y viene.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, capa_vacia, pegar_con_contorno, mostrar
from interfaz.fondos import detalles_ramas
from interfaz.fondos import cocina_ramas
from interfaz.fondos import estudio_partes

GLOBO = (560, 120)


def dibujar_calendario(lienzo: pygame.Surface, x: int, y: int) -> None:

    capa = capa_vacia()
    pygame.draw.rect(capa, (246, 242, 236), (x - 8, y - 8, 16, 16))
    pygame.draw.rect(capa, (200, 50, 60), (x - 8, y - 8, 16, 4))
    pegar_con_contorno(lienzo, capa)
    detalles_ramas.letras(lienzo, "HOY", x - 6, y - 2, (200, 50, 60))


def dibujar_medianoche(lienzo: pygame.Surface, x: int, y: int) -> None:

    pygame.draw.circle(lienzo, (240, 220, 140), (x - 5, y - 3), 5)
    pygame.draw.circle(lienzo, (246, 242, 236), (x - 3, y - 5), 4)
    capa = capa_vacia()
    pygame.draw.ellipse(capa, (246, 246, 250), (x - 1, y + 2, 12, 5))
    pegar_con_contorno(lienzo, capa)


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = pygame.Surface((ANCHO, ALTO))
    estudio_partes.dibujar_base(lienzo, tiempo)

    if tiempo % 6 < 3:
        cocina_ramas.globo_dibujo(lienzo, GLOBO, 20, 20, dibujar_calendario, estudio_partes.CABEZA_PAPA)
    else:
        cocina_ramas.globo_dibujo(lienzo, GLOBO, 22, 18, dibujar_medianoche, estudio_partes.CABEZA_PAPA)

    # EL TECLEO DE LA MAMA, QUE LLEGA DESDE EL OTRO CUARTO (LA PARED DE LA IZQUIERDA)
    for i in range(2):
        if math.sin(tiempo * 9 + i * 2) > 0.2:
            detalles_ramas.letras(lienzo, "TAC", 410 + i * 6, 240 + i * 14, (220, 210, 200))

    mostrar(ventana, lienzo)
