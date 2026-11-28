"""FONDO DIBUJADO CON CODIGO: "LO JURO POR MI MANO DERECHA".

La cocina del desayuno (cocina_ramas.py) con la otra madre jurando con la
mano en alto (como en trato_juego.py). Primero jura por la tumba de su
madre: en su globo sale una lapida, y Coraline niega con la cabeza. Luego
jura por su mano derecha: el globo cambia a una mano de dedos larguisimos, y
Coraline, sin saber por que, le cree. Se usa en cap08_r09.

Lo que se mueve (ciclo de 7 s): los dos globos, las rayitas de "no" sobre
Coraline, el destello en la mano levantada y los botones.
"""

import math

import pygame

from interfaz.fondos.pintura import capa_vacia, pegar_con_contorno, mostrar
from interfaz.fondos import sala_actrices
from interfaz.fondos import desayuno_otra_madre
from interfaz.fondos import cocina_ramas

GLOBO = (528, 98)
MANO = (cocina_ramas.X_MADRE - 25, 166)          # la mano del brazo levantado (personajes.dibujar_brazo_saludo)

CAPAS = {}


def dibujar_lapida(lienzo: pygame.Surface, x: int, y: int) -> None:

    capa = capa_vacia()
    pygame.draw.rect(capa, (150, 150, 160), (x - 6, y - 6, 12, 14), border_top_left_radius=6, border_top_right_radius=6)
    pygame.draw.line(capa, (90, 90, 100), (x, y - 3), (x, y + 4))
    pygame.draw.line(capa, (90, 90, 100), (x - 3, y - 1), (x + 3, y - 1))
    pygame.draw.rect(capa, (90, 140, 80), (x - 9, y + 7, 18, 3))
    pegar_con_contorno(lienzo, capa)


def dibujar_mano_larga(lienzo: pygame.Surface, x: int, y: int) -> None:

    """LA MANO DERECHA DE ELLA: PALIDA, CON DEDOS LARGUISIMOS Y UNAS ROJAS."""

    capa = capa_vacia()
    pygame.draw.ellipse(capa, (236, 226, 214), (x - 5, y, 10, 9))
    for i in range(4):
        dx = -4 + i * 3
        pygame.draw.line(capa, (236, 226, 214), (x + dx, y + 1), (x + dx - 1 + i // 2, y - 9 + abs(i - 1.5)), 2)
        capa.set_at((x + dx - 1 + i // 2, int(y - 10 + abs(i - 1.5))), (200, 30, 40))
    pygame.draw.line(capa, (236, 226, 214), (x + 5, y + 4), (x + 9, y), 2)
    pegar_con_contorno(lienzo, capa)


def dibujar_no(lienzo: pygame.Surface, tiempo: float) -> None:

    """CORALINE NIEGA CON LA CABEZA: RAYITAS CURVAS A LOS LADOS QUE VAN Y VIENEN."""

    x, y = cocina_ramas.CABEZA_CORALINE
    lado = 1 if math.sin(tiempo * 10) > 0 else -1
    pygame.draw.arc(lienzo, (250, 240, 220), (x - 4 + lado * 14, y + 8, 8, 10), 1.2 if lado > 0 else 4.4, 2.0 if lado > 0 else 5.2, 1)
    pygame.draw.line(lienzo, (250, 240, 220), (x + lado * 16, y + 10), (x + lado * 19, y + 12))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = cocina_ramas.crear_base("despedir", True)

    tiempo = pygame.time.get_ticks() / 1000
    fase = tiempo % 7

    lienzo = CAPAS["fijo"].copy()
    chocolate = desayuno_otra_madre.CHOCOLATE
    sala_actrices.dibujar_vapor(lienzo, chocolate[0], chocolate[1] - 10, tiempo)
    cocina_ramas.botones(lienzo, tiempo)

    if fase < 3:
        cocina_ramas.globo_dibujo(lienzo, GLOBO, 22, 22, dibujar_lapida)
        if fase > 1:
            dibujar_no(lienzo, tiempo)
    else:
        cocina_ramas.globo_dibujo(lienzo, GLOBO, 22, 22, dibujar_mano_larga)
        if math.sin(tiempo * 3) > 0.4:
            for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                pygame.draw.line(lienzo, (255, 246, 210), (MANO[0] + dx * 4, MANO[1] + dy * 4),
                                 (MANO[0] + dx * 7, MANO[1] + dy * 7))

    mostrar(ventana, lienzo)
