"""PARTES DEL ATICO DE LAS RATAS PARA LAS RAMAS DEL CAPITULO 10.

Las ramas de cap10_n02 y del minijuego (r02, r09, r10, r11, r16 y r17) pasan
en el atico de atico_otro.py con el hombre hecho de ratas de
hombre_ratas.py. Aqui esta lo que se repite:

- crear_base(): el atico con la puerta entreabierta, la luz morada detras
  del hombre de ratas y Coraline (sin la piedra en el ojo).
- dibujar_rata_canica(): la rata mas grande, la favorita de ella, con la
  tercera canica entre las garras brillando como estrella.
- hombre_entero(): el hombre de ratas sin desarmarse (para las escenas donde
  solo habla).
"""

import math

import pygame

from interfaz.fondos.pintura import brillo
from interfaz.fondos import personajes
from interfaz.fondos import atico_otro
from interfaz.fondos import hombre_ratas
from interfaz.fondos import detalles_ramas
from interfaz.fondos import partes_ramas

Y_PISO = hombre_ratas.Y_PISO
X_HOMBRE = hombre_ratas.X_HOMBRE
PUERTA = hombre_ratas.PUERTA
CARA_HOMBRE = (X_HOMBRE, Y_PISO - 150)


def crear_base(x_coraline: int) -> pygame.Surface:

    lienzo = atico_otro.crear_cuarto().copy()
    hombre_ratas.dibujar_puerta(lienzo)
    brillo(lienzo, (X_HOMBRE, Y_PISO - 110), 110, (170, 130, 200), 70)

    if x_coraline > 0:
        personajes.dibujar_coraline_chica(lienzo, x_coraline, Y_PISO, True)

    partes_ramas.orillas(lienzo)

    return lienzo


def hombre_entero(lienzo: pygame.Surface, tiempo: float) -> None:

    """EL HOMBRE DE RATAS ARMADO (EN SU CICLO SE DESARMA DESPUES DE 5 s: AQUI NUNCA LLEGA)."""

    hombre_ratas.dibujar_hombre(lienzo, tiempo % 4.5)


def dibujar_rata_canica(lienzo: pygame.Surface, x: int, y: int, mira_derecha: bool, tiempo: float) -> None:

    """LA RATA MAS GRANDE (AL DOBLE) CON LA CANICA QUE BRILLA COMO ESTRELLA EN LAS GARRAS."""

    personajes.dibujar_rata_negra(lienzo, x, y, mira_derecha, tiempo, 2)

    lado = 1 if mira_derecha else -1
    canica = (x + lado * 16, y - 8)
    late = (math.sin(tiempo * 4) + 1) / 2

    detalles_ramas.luz(lienzo, canica, 18, (200, 240, 210), int(20 + late * 40))
    pygame.draw.circle(lienzo, (20, 20, 26), canica, 4)
    pygame.draw.circle(lienzo, (170, 230, 190), canica, 3)
    lienzo.set_at((canica[0] - 1, canica[1] - 1), (255, 255, 255))

    if late > 0.6:
        largo = 4 + int((late - 0.6) * 15)
        for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            pygame.draw.line(lienzo, (255, 250, 220), (canica[0] + dx * 5, canica[1] + dy * 5),
                             (canica[0] + dx * (5 + largo), canica[1] + dy * (5 + largo)))
