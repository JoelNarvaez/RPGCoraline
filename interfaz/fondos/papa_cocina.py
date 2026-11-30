"""FONDO DIBUJADO CON CODIGO: "LO MAS PELIGROSO DE ESTA CASA ES CUANDO TU PAPA COCINA"."""

import math

import pygame

from interfaz.fondos.pintura import capa_vacia, pegar_con_contorno, mostrar
from interfaz.fondos import detalles_ramas
from interfaz.fondos import cocina_ramas
from interfaz.fondos import tele_ramas

GLOBO = (556, 100)

CAPAS = {}


def dibujar_olla(lienzo: pygame.Surface, x: int, y: int) -> None:

    capa = capa_vacia()
    pygame.draw.rect(capa, (120, 120, 130), (x - 7, y - 1, 14, 8))
    pygame.draw.line(capa, (90, 90, 100), (x - 10, y), (x - 7, y), 2)
    pygame.draw.line(capa, (90, 90, 100), (x + 7, y), (x + 10, y), 2)
    pegar_con_contorno(lienzo, capa)
    pygame.draw.polygon(lienzo, (250, 140, 40), [(x - 5, y + 9), (x, y + 5), (x + 5, y + 9)])
    for dx, dy, r in [(-3, -4, 3), (1, -7, 4), (-1, -11, 3)]:
        pygame.draw.circle(lienzo, (50, 46, 50), (x + dx, y + dy), r)


def dibujar_carino(lienzo: pygame.Surface, tiempo: float) -> None:

    """UN CORAZONCITO QUE SALE DE LA MAMA Y LLEGA HASTA LA CABEZA DE CORALINE."""

    fase = (tiempo % 3) / 3
    inicio = (tele_ramas.BOCA_MAMA[0], tele_ramas.BOCA_MAMA[1] - 10)
    fin = tele_ramas.CABEZA_CORALINE
    x = int(inicio[0] + (fin[0] - inicio[0]) * fase)
    y = int(inicio[1] + (fin[1] - 10 - inicio[1]) * fase) - int(math.sin(fase * math.pi) * 14)
    detalles_ramas.corazon(lienzo, x - 7, y, (240, 120, 150), 2)


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = tele_ramas.crear_sala(True)

    tiempo = pygame.time.get_ticks() / 1000
    fase = tiempo % 7

    lienzo = CAPAS["fijo"].copy()
    tele_ramas.vapor(lienzo, tiempo)

    if fase < 4:
        cocina_ramas.globo_dibujo(lienzo, GLOBO, 24, 22, dibujar_olla, tele_ramas.BOCA_MAMA)
        if fase > 1.5:
            brinco = int(abs(math.sin(tiempo * 6)) * 3)
            detalles_ramas.letras(lienzo, "JA", tele_ramas.X_MAMA + 10, 150 - brinco, (240, 140, 170), 2)
    else:
        dibujar_carino(lienzo, tiempo)

    mostrar(ventana, lienzo)
