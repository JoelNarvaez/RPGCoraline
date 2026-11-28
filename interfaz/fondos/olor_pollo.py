"""FONDO DIBUJADO CON CODIGO: POR DEBAJO DE LA PUERTA SALE OLOR A POLLO ASADO.

El salon de la puerta pequena (salon_partes.py), ya casi de noche. Pasa media
hora y nadie llega. Por la rendija de abajo de la puerta salen rizos calidos
de olor a pollo asado y pan recien horneado (los de olor_dulce.py), que van
directo a la nariz de Coraline. A Coraline le gruñe el estomago ("GRR") y en
la pared el reloj sigue corriendo. Se usa en cap03_r17.

Lo que se mueve: los rizos de olor con el pollito y el pan, el "GRR" que
tiembla, y el reloj de la pared.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, mezclar, mostrar
from interfaz.fondos import personajes
from interfaz.fondos import olor_dulce
from interfaz.fondos import detalles_ramas
from interfaz.fondos import tele_ramas
from interfaz.fondos import salon_partes

Y_PISO = salon_partes.Y_PISO
PUERTA = salon_partes.PUERTA
X_CORALINE = 430
NARIZ = (X_CORALINE + 14, Y_PISO - 66)

CAPAS = {}


def crear_fijo() -> pygame.Surface:

    lienzo = salon_partes.crear_salon(70)
    personajes.dibujar_coraline_chica(lienzo, X_CORALINE, Y_PISO, True)

    return lienzo


def dibujar_olor(lienzo: pygame.Surface, tiempo: float) -> None:

    """RIZOS QUE SALEN DE ABAJO DE LA PUERTA Y SUBEN HASTA LA NARIZ DE CORALINE."""

    inicio = (PUERTA.centerx, PUERTA.bottom - 2)

    for i in range(3):
        fase = (tiempo * 0.35 + i / 3) % 1
        capa = pygame.Surface((ANCHO, ALTO), pygame.SRCALPHA)
        puntos = []
        for k in range(8):
            t = min(1.0, fase + k * 0.03)
            x = int(inicio[0] + (NARIZ[0] - inicio[0]) * t)
            y = int(inicio[1] + (NARIZ[1] - inicio[1]) * t) + int(math.sin(t * 12 + i) * 4)
            puntos.append((x, y))
        color = mezclar((250, 190, 110), (250, 230, 190), fase)
        pygame.draw.lines(capa, (*color, int(220 * (1 - fase))), False, puntos, 2)
        lienzo.blit(capa, (0, 0))
        if i < 2 and fase < 0.8:
            olor_dulce.dibujar_icono(lienzo, i, puntos[-1][0], puntos[-1][1] - 6)


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()
    tele_ramas.manecillas(lienzo, (540, 120), 9, tiempo, 3)
    dibujar_olor(lienzo, tiempo)

    if math.sin(tiempo * 2) > 0.3:
        temblor = int(math.sin(tiempo * 30))
        detalles_ramas.letras(lienzo, "GRR", X_CORALINE - 28 + temblor, Y_PISO - 46, (240, 200, 120), 2)

    mostrar(ventana, lienzo)
