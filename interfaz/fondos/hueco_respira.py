"""FONDO DIBUJADO CON CODIGO: POR LA PIEDRA, EL HUECO BLANCO ES GRIS Y RESPIRA.

Desde los ojos de Coraline, como en vista_piedra.py: el hueco que escarbo
entre las flores de papel (tierra_mentiras.py), al doble. Sin la piedra es
blanco y quieto. Por el agujero de la piedra es gris oscuro y se mueve: unos
anillos se inflan y desinflan, como si algo respirara ahi abajo. Se usa en
cap09_r08.

Lo que se mueve: la piedra pasa por el hueco (se queda ahi) y por el agujero
los anillos respiran; afuera las flores se doblan.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, mostrar
from interfaz.fondos import cocina_ramas
from interfaz.fondos import jardin_torcido
from interfaz.fondos import tierra_mentiras

ZONA = pygame.Rect(320, 170, ANCHO // 2, ALTO // 2)
HUECO = tierra_mentiras.HUECO

CAPAS = {}


def en_pantalla(x: float, y: float) -> tuple:

    return (int((x - ZONA.x) * 2), int((y - ZONA.y) * 2))


CENTRO_HUECO = en_pantalla(HUECO.centerx, HUECO.centery)
PUNTOS = [CENTRO_HUECO, (CENTRO_HUECO[0] - 50, CENTRO_HUECO[1] - 30), CENTRO_HUECO]


def jardin(lienzo: pygame.Surface) -> None:

    jardin_torcido.casa_ondulada(lienzo, 0)
    jardin_torcido.flores_de_papel(lienzo, 0, 430, HUECO.x - 8, HUECO.bottom + 2)
    jardin_torcido.flores_de_papel(lienzo, 3, HUECO.right + 12, ANCHO, HUECO.bottom + 2)
    tierra_mentiras.dibujar_hueco(lienzo, 0)


def dibujar_respiracion(verdad: pygame.Surface, tiempo: float) -> None:

    """EL HUECO DE VERDAD: GRIS OSCURO, CON ANILLOS QUE SE INFLAN Y DESINFLAN DESDE EL CENTRO."""

    x, y = CENTRO_HUECO
    respira = (math.sin(tiempo * 1.6) + 1) / 2
    ancho = HUECO.width * 2
    alto = HUECO.height * 2

    pygame.draw.ellipse(verdad, (40, 40, 46), (x - ancho // 2, y - alto // 2, ancho, alto))

    for i in range(4):
        k = (i + respira) / 4
        rect = pygame.Rect(0, 0, int(ancho * k), int(alto * k))
        rect.center = (x, y)
        gris = 60 + i * 14
        pygame.draw.ellipse(verdad, (gris, gris, gris + 6), rect, 2)


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "afuera" not in CAPAS:
        CAPAS.update(cocina_ramas.preparar_vista(ZONA, jardin, jardin))

    tiempo = pygame.time.get_ticks() / 1000
    centro = cocina_ramas.recorrido(PUNTOS, tiempo, 3)

    verdad = CAPAS["verdad"].copy()
    dibujar_respiracion(verdad, tiempo)

    mostrar(ventana, cocina_ramas.pegar_vista(CAPAS, centro, verdad))
