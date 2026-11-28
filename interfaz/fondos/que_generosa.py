"""FONDO DIBUJADO CON CODIGO: "ESTAN EN ALGUN LUGAR DE ESTE MUNDO. ¿VES? QUE GENEROSA SOY".

La cocina del desayuno (cocina_ramas.py). Coraline pidio una pista. La otra
madre, divertida, primero dice que no (un globo con un candado); luego lo
piensa mejor y le da la "pista": en su globo aparece su mundo, chiquito y
redondo como un planeta, con la casa rosa encima y signos de pregunta
alrededor. Destellos de satisfaccion le rodean la cara. Se usa en cap08_r02.

Lo que se mueve (ciclo de 7 s): el candado, luego el mundito que gira con
sus signos de pregunta; los destellos y los botones.
"""

import math

import pygame

from interfaz.fondos.pintura import capa_vacia, pegar_con_contorno, mostrar
from interfaz.fondos import sala_actrices
from interfaz.fondos import desayuno_otra_madre
from interfaz.fondos import partes_ramas
from interfaz.fondos import cocina_ramas

GLOBO = (536, 100)

CAPAS = {}


def dibujar_candado(lienzo: pygame.Surface, x: int, y: int) -> None:

    capa = capa_vacia()
    pygame.draw.arc(capa, (160, 160, 170), (x - 4, y - 9, 8, 10), 0, 3.2, 2)
    pygame.draw.rect(capa, (230, 180, 70), (x - 6, y - 4, 12, 10), border_radius=2)
    pygame.draw.rect(capa, (100, 70, 30), (x - 1, y - 1, 2, 3))
    pegar_con_contorno(lienzo, capa)


def dibujar_mundito(lienzo: pygame.Surface, x: int, y: int) -> None:

    """EL OTRO MUNDO COMO UN PLANETITA: PASTO, LA CASA ROSA ENCIMA Y UNA ORILLA BLANCA (DONDE SE ACABA)."""

    capa = capa_vacia()
    pygame.draw.circle(capa, (110, 170, 100), (x, y + 3), 9)
    pygame.draw.circle(capa, (240, 240, 236), (x + 6, y + 6), 4)
    pygame.draw.rect(capa, (226, 150, 170), (x - 4, y - 9, 7, 6))
    pygame.draw.polygon(capa, (110, 60, 80), [(x - 5, y - 9), (x - 1, y - 13), (x + 4, y - 9)])
    pegar_con_contorno(lienzo, capa)


def dibujar_preguntas(lienzo: pygame.Surface, tiempo: float) -> None:

    """SIGNOS DE PREGUNTA QUE GIRAN ALREDEDOR DEL MUNDITO (EL GLOBO ESTA AL DOBLE)."""

    for i in range(3):
        angulo = tiempo * 1.2 + i * 2.1
        x = GLOBO[0] + int(math.cos(angulo) * 22) - 3
        y = GLOBO[1] + int(math.sin(angulo) * 16) - 5
        partes_ramas.letras_al_reves(lienzo, "?", x, y, (200, 60, 90), 2)


def dibujar_destellos(lienzo: pygame.Surface, tiempo: float) -> None:

    for i in range(4):
        fase = (tiempo * 0.8 + i / 4) % 1
        angulo = i * 1.6 + 0.5
        x = cocina_ramas.X_MADRE + int(math.cos(angulo) * (14 + fase * 8))
        y = 140 + int(math.sin(angulo) * (10 + fase * 6))
        if fase < 0.6:
            for dx, dy in [(0, 0), (-1, 0), (1, 0), (0, -1), (0, 1)]:
                lienzo.set_at((x + dx, y + dy), (255, 236, 160))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = cocina_ramas.crear_base("normal")

    tiempo = pygame.time.get_ticks() / 1000
    fase = tiempo % 7

    lienzo = CAPAS["fijo"].copy()
    chocolate = desayuno_otra_madre.CHOCOLATE
    sala_actrices.dibujar_vapor(lienzo, chocolate[0], chocolate[1] - 10, tiempo)
    cocina_ramas.botones(lienzo, tiempo)

    if fase < 2.5:
        cocina_ramas.globo_dibujo(lienzo, GLOBO, 20, 20, dibujar_candado)
    else:
        cocina_ramas.globo_dibujo(lienzo, GLOBO, 30, 28, dibujar_mundito)
        dibujar_preguntas(lienzo, tiempo)
        dibujar_destellos(lienzo, tiempo)

    mostrar(ventana, lienzo)
