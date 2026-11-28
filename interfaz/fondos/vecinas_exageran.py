"""FONDO DIBUJADO CON CODIGO: "LAS VECINAS EXAGERAN TODO PORQUE FUERON ACTRICES".

La sala de la tele con la mama y su cafe (tele_ramas.py). La mama escucha a
medias y explica que las vecinas hacen drama de todo: en su globo aparecen
las dos mascaras del teatro (la que rie y la que llora) y despues un
estornudo dramatico (para ellas hasta un resfriado es una tragedia).
Coraline no queda convencida ("..."). Se usa en cap02_r06.

Lo que se mueve: el globo que cambia de las mascaras al estornudo (ciclo de
6 s), el vapor del cafe y los puntitos de Coraline.
"""

import pygame

from interfaz.fondos.pintura import capa_vacia, pegar_con_contorno, mostrar
from interfaz.fondos import detalles_ramas
from interfaz.fondos import cocina_ramas
from interfaz.fondos import tele_ramas

GLOBO = (556, 100)

CAPAS = {}


def dibujar_mascaras(lienzo: pygame.Surface, x: int, y: int) -> None:

    capa = capa_vacia()
    pygame.draw.ellipse(capa, (250, 230, 150), (x - 11, y - 6, 10, 12))
    pygame.draw.ellipse(capa, (170, 190, 230), (x + 1, y - 6, 10, 12))
    pegar_con_contorno(lienzo, capa)
    pygame.draw.arc(lienzo, (60, 40, 40), (x - 9, y - 1, 6, 4), 3.4, 6.0)         # sonrie
    pygame.draw.arc(lienzo, (60, 40, 40), (x + 3, y + 1, 6, 4), 0.3, 2.8)         # llora
    pygame.draw.rect(lienzo, (60, 40, 40), (x - 9, y - 3, 1, 1))
    pygame.draw.rect(lienzo, (60, 40, 40), (x - 4, y - 3, 1, 1))
    pygame.draw.rect(lienzo, (60, 40, 40), (x + 3, y - 3, 1, 1))
    pygame.draw.rect(lienzo, (60, 40, 40), (x + 8, y - 3, 1, 1))
    pygame.draw.rect(lienzo, (120, 170, 230), (x + 4, y, 1, 2))


def dibujar_estornudo(lienzo: pygame.Surface, x: int, y: int) -> None:

    detalles_ramas.letras(lienzo, "ACHU!", x - 9, y - 6, (200, 60, 80))
    for i in range(4):
        lienzo.set_at((x - 6 + i * 4, y + 3 + i % 2), (150, 200, 240))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = tele_ramas.crear_sala(True)

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()
    tele_ramas.vapor(lienzo, tiempo)

    if tiempo % 6 < 3:
        cocina_ramas.globo_dibujo(lienzo, GLOBO, 26, 18, dibujar_mascaras, tele_ramas.BOCA_MAMA)
    else:
        cocina_ramas.globo_dibujo(lienzo, GLOBO, 26, 18, dibujar_estornudo, tele_ramas.BOCA_MAMA)

    x, y = tele_ramas.CABEZA_CORALINE
    for i in range(int(tiempo * 1.5) % 4):
        pygame.draw.rect(lienzo, (250, 240, 220), (x - 6 + i * 5, y - 8, 2, 2))

    mostrar(ventana, lienzo)
