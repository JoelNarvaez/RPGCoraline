"""FONDO DIBUJADO CON CODIGO: POR LA RENDIJA DE LOS LADRILLOS LLEGA UN OLOR DULCE.

Los ladrillos de la puerta pequena, de cerca (al doble). Entre dos ladrillos
hay una rendija negra; Coraline pega un ojo y no ve nada. Pero por la
rendija sale, en rizos calidos, olor a pollo asado y pan recien horneado:
un pollito dorado y un pan flotan dentro del olor. Se usa en cap01_r21.

Lo que se mueve: los rizos de olor que salen de la rendija y suben, el
pollito y el pan que flotan y se desvanecen, un brillo en la rendija.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, capa_vacia, pegar_con_contorno, mezclar, mostrar
from interfaz.fondos import partes_ramas
from interfaz.fondos import ladrillos_partes

PUERTA = ladrillos_partes.PUERTA
RENDIJA = (PUERTA.centerx + 4, PUERTA.y + 34)
ACERCAMIENTO = (300, 150)

CAPAS = {}


def crear_fijo() -> pygame.Surface:

    lienzo = ladrillos_partes.crear_salon(0, 0, False)
    pygame.draw.line(lienzo, (6, 4, 8), (RENDIJA[0], RENDIJA[1] - 6), (RENDIJA[0] + 1, RENDIJA[1] + 6))

    return lienzo


def dibujar_icono(lienzo: pygame.Surface, cual: int, x: int, y: int) -> None:

    capa = capa_vacia()
    if cual == 0:
        pygame.draw.ellipse(capa, (210, 130, 60), (x - 5, y - 3, 10, 7))
        pygame.draw.line(capa, (240, 230, 210), (x + 4, y - 1), (x + 7, y - 3), 2)
    else:
        pygame.draw.ellipse(capa, (220, 170, 100), (x - 6, y - 3, 12, 6))
        pygame.draw.line(capa, (180, 120, 60), (x - 2, y - 2), (x, y), 1)
    pegar_con_contorno(lienzo, capa)


def dibujar_olor(lienzo: pygame.Surface, tiempo: float) -> None:

    for i in range(4):
        fase = (tiempo * 0.35 + i / 4) % 1
        alfa = int(220 * (1 - fase))
        capa = pygame.Surface((ANCHO, ALTO), pygame.SRCALPHA)
        puntos = []
        for k in range(10):
            x = RENDIJA[0] + 2 + k * 3 + int(fase * 40)
            y = RENDIJA[1] - int(fase * 50) + int(math.sin(k * 0.8 + tiempo * 3 + i) * 3) - k
            puntos.append((x, y))
        color = mezclar((250, 200, 120), (250, 240, 200), fase)
        pygame.draw.lines(capa, (*color, alfa), False, puntos, 2)
        lienzo.blit(capa, (0, 0))

        if i < 2 and fase < 0.8:
            dibujar_icono(lienzo, i, puntos[-1][0] + 4, puntos[-1][1] - 4)


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    if math.sin(tiempo * 2) > 0.7:
        lienzo.set_at(RENDIJA, (255, 220, 150))

    dibujar_olor(lienzo, tiempo)

    mostrar(ventana, partes_ramas.acercar(lienzo, ACERCAMIENTO[0], ACERCAMIENTO[1]))
