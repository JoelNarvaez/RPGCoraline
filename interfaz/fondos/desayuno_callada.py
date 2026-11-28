"""FONDO DIBUJADO CON CODIGO: CORALINE COME CALLADA Y LA OTRA MADRE HABLA SOLA.

La cocina del desayuno (cocina_ramas.py). Coraline come sin decir nada. La
otra madre habla y habla: en su globo pasan, uno tras otro, un sol (el clima
perfecto), un sueter (la ropa nueva) y una cuerda de saltar (los juegos que
jugaban las ninas antes). Esa ultima se queda flotando mas tiempo y tiembla.
Se usa en cap08_r01.

Lo que se mueve: el globo cambia de dibujo (ciclo de 8 s), el tenedor de
Coraline sube y baja, el vapor del chocolate y los botones.
"""

import math

import pygame

from interfaz.fondos.pintura import capa_vacia, pegar_con_contorno, mostrar
from interfaz.fondos import sala_actrices
from interfaz.fondos import desayuno_otra_madre
from interfaz.fondos import cocina_ramas

GLOBO = (540, 104)

CAPAS = {}


def dibujar_sol(lienzo: pygame.Surface, x: int, y: int) -> None:

    pygame.draw.circle(lienzo, (250, 200, 60), (x, y), 5)
    for i in range(8):
        angulo = i * math.pi / 4
        pygame.draw.line(lienzo, (250, 200, 60), (x + int(math.cos(angulo) * 7), y + int(math.sin(angulo) * 7)),
                         (x + int(math.cos(angulo) * 9), y + int(math.sin(angulo) * 9)))


def dibujar_sueter(lienzo: pygame.Surface, x: int, y: int) -> None:

    capa = capa_vacia()
    pygame.draw.rect(capa, (140, 140, 150), (x - 5, y - 5, 10, 11))
    pygame.draw.polygon(capa, (140, 140, 150), [(x - 5, y - 5), (x - 10, y + 2), (x - 8, y + 4), (x - 5, y)])
    pygame.draw.polygon(capa, (140, 140, 150), [(x + 5, y - 5), (x + 10, y + 2), (x + 8, y + 4), (x + 5, y)])
    for i in range(3):
        capa.set_at((x - 3 + i * 3, y + 1), (250, 240, 160))           # estrellitas del sueter
    pegar_con_contorno(lienzo, capa)


def dibujar_cuerda(lienzo: pygame.Surface, x: int, y: int) -> None:

    pygame.draw.arc(lienzo, (200, 60, 80), (x - 9, y - 6, 18, 14), 3.4, 6.0, 1)
    pygame.draw.rect(lienzo, (150, 90, 50), (x - 11, y - 2, 3, 6))
    pygame.draw.rect(lienzo, (150, 90, 50), (x + 8, y - 2, 3, 6))


def dibujar_globo(lienzo: pygame.Surface, tiempo: float) -> None:

    fase = tiempo % 8

    if fase < 2:
        cocina_ramas.globo_dibujo(lienzo, GLOBO, 22, 20, dibujar_sol)
    elif fase < 4:
        cocina_ramas.globo_dibujo(lienzo, GLOBO, 22, 20, dibujar_sueter)
    elif fase < 7.5:
        # LOS JUEGOS DE ANTES: EL GLOBO TIEMBLA UN POQUITO, COMO SI LA PALABRA PESARA
        temblor = int(math.sin(tiempo * 20)) if fase > 5 else 0
        cocina_ramas.globo_dibujo(lienzo, (GLOBO[0] + temblor, GLOBO[1]), 26, 20, dibujar_cuerda)


def dibujar_tenedor(lienzo: pygame.Surface, tiempo: float) -> None:

    """EL TENEDOR VA DEL PLATO A LA BOCA DE CORALINE, DESPACITO."""

    subida = (math.sin(tiempo * 1.6) + 1) / 2
    x = desayuno_otra_madre.X_CORALINE + 14
    y = 232 - int(subida * 12)
    pygame.draw.line(lienzo, (190, 190, 200), (x, y), (x + 6, y + 6))
    pygame.draw.rect(lienzo, (200, 140, 70), (x - 1, y - 2, 3, 2))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = cocina_ramas.crear_base("normal")

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    chocolate = desayuno_otra_madre.CHOCOLATE
    sala_actrices.dibujar_vapor(lienzo, chocolate[0], chocolate[1] - 10, tiempo)
    cocina_ramas.botones(lienzo, tiempo)
    dibujar_tenedor(lienzo, tiempo)
    dibujar_globo(lienzo, tiempo)

    mostrar(ventana, lienzo)
