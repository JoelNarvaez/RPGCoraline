"""FONDO DIBUJADO CON CODIGO: UNA VOZ HECHA DE MUCHAS BOCAS PEQUENITAS.

El atico del otro mundo (atico_voz.py). La voz dice que es el que entrena a
los ratones, pero en lo oscuro del fondo no hay ratones: hay ratas, muchas,
y cada una abre la boquita al mismo tiempo. De cada boca salen ondas chiquitas
que se juntan en una sola voz hacia Coraline. Se usa en cap10_r06.

Lo que se mueve: las ratas del rincon abren y cierran la boca (cada una a su
ritmo), las ondas de cada boca, los ojos rojos y la neblina.
"""

import math

import pygame

from interfaz.fondos.pintura import mostrar
from interfaz.fondos import personajes
from interfaz.fondos import atico_otro
from interfaz.fondos import atico_voz
from interfaz.fondos import detalles_ramas

X_CORALINE = atico_voz.X_CORALINE
Y_PISO = atico_voz.Y_PISO
OREJA = atico_voz.OREJA

# DONDE PISA CADA RATA DEL RINCON (x, y, MIRA A LA DERECHA)
RATAS = [(560, 160, False), (600, 128, False), (584, 214, False), (624, 186, False),
         (546, 260, False), (612, 250, False), (580, Y_PISO - 2, False), (530, Y_PISO - 2, False)]

CAPAS = {}


def dibujar_ratas(lienzo: pygame.Surface, tiempo: float) -> None:

    """LAS RATAS DEL RINCON, CADA UNA CON SU BOCA QUE SE ABRE (UN PUNTITO ROSA) Y SU ONDA."""

    for i, (x, y, mira) in enumerate(RATAS):

        personajes.dibujar_rata_negra(lienzo, x, y, mira, tiempo + i * 0.4)

        if math.sin(tiempo * 8 + i * 1.7) > 0.2:
            boca = (x - 9, y - 4)
            pygame.draw.rect(lienzo, (230, 120, 140), (boca[0], boca[1], 2, 2))
            detalles_ramas.ondas(lienzo, boca, tiempo * 1.5 + i * 0.3, (200, 180, 210), False, 2, 0.6)


def dibujar_voz(lienzo: pygame.Surface, tiempo: float) -> None:

    """HILOS DE VOZ QUE VAN DE LAS RATAS HASTA LA OREJA DE CORALINE Y SE JUNTAN EN UNO."""

    for i, (x, y, mira) in enumerate(RATAS[:5]):
        fase = (tiempo * 0.6 + i * 0.2) % 1
        px = int(x - 10 + (OREJA[0] - x + 10) * fase)
        py = int(y - 4 + (OREJA[1] - y + 4) * fase) + int(math.sin(fase * 12 + i) * 3)
        lienzo.set_at((px, py), (220, 200, 230))
        lienzo.set_at((px + 1, py), (160, 140, 180))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = atico_voz.crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    atico_otro.dibujar_luz_trampilla(lienzo, tiempo)
    dibujar_ratas(lienzo, tiempo)
    dibujar_voz(lienzo, tiempo)
    detalles_ramas.gotita(lienzo, X_CORALINE - 10, Y_PISO - 88)
    atico_otro.dibujar_neblina(lienzo, tiempo)

    mostrar(ventana, lienzo)
