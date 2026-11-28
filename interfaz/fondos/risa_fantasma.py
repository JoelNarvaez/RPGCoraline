"""FONDO DIBUJADO CON CODIGO: LA NINA DE LA COFIA SE RIE BAJITO, COMO UN SUSPIRO.

El hueco de hueco_espejo.py visto de cerca (al doble), con las paredes casi
borradas. Coraline le dijo a la voz que no tuviera miedo; la nina de la
cofia flota muy cerca, inclinada hacia ella, y se rie sin maldad. Se usa en
cap07_r09.

Lo que se mueve: la nina flota; de su boca salen rizos de aire palido (la
risa, que suena como suspiro) y Coraline se queda con la gotita de nervios.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO
from interfaz.fondos.pintura import mostrar
from interfaz.fondos import hueco_espejo
from interfaz.fondos import personajes
from interfaz.fondos import detalles_ramas
from interfaz.fondos import partes_ramas

Y_PISO = hueco_espejo.Y_PISO
X_CORALINE = 506
NINA = (548, 190)
ACERCAMIENTO = (280, 135)

CAPAS = {}


def crear_fijo() -> pygame.Surface:

    lienzo = pygame.Surface((ANCHO, ALTO))

    hueco_espejo.dibujar_hueco(lienzo, 0.4)
    detalles_ramas.luz(lienzo, (NINA[0], NINA[1] + 36), 56, (190, 206, 246), 44)
    personajes.dibujar_coraline_chica(lienzo, X_CORALINE, Y_PISO, True)

    return lienzo


def dibujar_nina(lienzo: pygame.Surface, tiempo: float) -> None:

    """LA NINA, UN POCO INCLINADA HACIA CORALINE, CON LOS OJITOS ENTRECERRADOS DE RISA."""

    sprite = hueco_espejo.sprite_fantasma("cofia").copy()

    # OJITOS CERRADOS EN ARCO (SE RIE) Y BOCA ABIERTA CHIQUITA
    pygame.draw.rect(sprite, hueco_espejo.COLOR_FANTASMA, (14, 12, 12, 10))
    for x in (15, 23):
        pygame.draw.line(sprite, hueco_espejo.COLOR_FANTASMA_OJOS, (x, 14), (x + 1, 13))
        pygame.draw.line(sprite, hueco_espejo.COLOR_FANTASMA_OJOS, (x + 2, 13), (x + 3, 14))
    pygame.draw.rect(sprite, hueco_espejo.COLOR_FANTASMA_OJOS, (19, 18, 3, 2))

    sprite = pygame.transform.rotate(sprite, 8)
    sprite.set_alpha(175)

    flota = int(math.sin(tiempo * 1.4) * 3)
    lienzo.blit(sprite, (NINA[0] - sprite.get_width() // 2, NINA[1] + flota))


def dibujar_risa(lienzo: pygame.Surface, tiempo: float) -> None:

    """RIZOS DE AIRE QUE SALEN DE LA BOCA DE LA NINA HACIA CORALINE Y SE DESHACEN."""

    boca = (NINA[0] - 4, NINA[1] + 20 + int(math.sin(tiempo * 1.4) * 3))

    for i in range(3):

        fase = (tiempo * 0.45 + i / 3) % 1
        x = boca[0] - int(fase * 30)
        y = boca[1] - int(fase * 14) + int(math.sin(fase * 9 + i) * 3)
        alfa = int(200 * (1 - fase))

        capa = pygame.Surface((10, 8), pygame.SRCALPHA)
        pygame.draw.arc(capa, (220, 230, 250, alfa), (0, 0, 8, 7), 0.5, 4.5)
        pygame.draw.arc(capa, (220, 230, 250, alfa), (3, 2, 6, 5), 3.6, 6.2)
        lienzo.blit(capa, (x, y))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    dibujar_nina(lienzo, tiempo)
    dibujar_risa(lienzo, tiempo)

    if tiempo % 3 < 2:
        detalles_ramas.gotita(lienzo, X_CORALINE - 10, Y_PISO - 88)

    mostrar(ventana, partes_ramas.acercar(lienzo, ACERCAMIENTO[0], ACERCAMIENTO[1]))
