"""FONDO DIBUJADO CON CODIGO: LA PIEDRA TIBIA EN LA OSCURIDAD.

Desde los ojos de Coraline, como en vista_piedra.py: en lo negro del hueco
detras del espejo, su mano con guante levanta la piedra con agujero. No se ve
nada todavia, pero la piedra esta tibia, como viva, y en el fondo del
agujero brilla una lucecita igual que una estrella muy lejos. Se usa en
cap07_r05.

Lo que se mueve: la luz tibia que late alrededor de la piedra, la estrella
del agujero que titila y se hace cruz, motitas de polvo y un temblorcito de
la mano.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO
from interfaz.fondos.pintura import mostrar
from interfaz.fondos import hueco_espejo
from interfaz.fondos import detalles_ramas
from interfaz.fondos import partes_ramas
from interfaz.fondos import piedra
from interfaz.fondos import vista_piedra

CENTRO = (510, 226)
RADIO_AGUJERO = vista_piedra.RADIO_AGUJERO
BORDE = vista_piedra.BORDE_PIEDRA

CAPAS = {}


def crear_fondo() -> pygame.Surface:

    """LAS TABLAS DEL HUECO, CASI NEGRAS, Y UN POCO DE LUZ FRIA DEL VIDRIO A LA DERECHA."""

    fondo = pygame.Surface((ANCHO, ALTO))
    fondo.fill(hueco_espejo.COLOR_NEGRO)

    for y in range(0, ALTO, 40):
        pygame.draw.rect(fondo, (20, 16, 22), (0, y, ANCHO, 38))
        x = (y * 53) % 200 + 60
        pygame.draw.line(fondo, (10, 8, 12), (x, y), (x, y + 38), 2)
        pygame.draw.line(fondo, (10, 8, 12), (x + 280, y), (x + 280, y + 38), 2)

    detalles_ramas.luz(fondo, (ANCHO, 200), 220, (70, 90, 140), 40)
    partes_ramas.orillas(fondo)

    return fondo


def dibujar_estrella(lienzo: pygame.Surface, centro: tuple, tiempo: float) -> None:

    """LO QUE SE VE POR EL AGUJERO: NEGRO PROFUNDO Y UNA ESTRELLITA MUY LEJOS."""

    pygame.draw.circle(lienzo, (2, 2, 6), centro, RADIO_AGUJERO)

    x, y = centro[0] + 8, centro[1] - 6
    fuerza = (math.sin(tiempo * 2.2) + 1) / 2

    detalles_ramas.luz(lienzo, (x, y), 16, (255, 230, 170), int(20 + fuerza * 40))
    pygame.draw.rect(lienzo, (255, 250, 230), (x - 1, y - 1, 2, 2))

    if fuerza > 0.6:
        largo = 2 + int((fuerza - 0.6) * 15)
        for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            pygame.draw.line(lienzo, (255, 240, 200), (x + dx * 2, y + dy * 2), (x + dx * largo, y + dy * largo))


def dibujar_tibieza(lienzo: pygame.Surface, centro: tuple, tiempo: float) -> None:

    """UN HALO TIBIO ALREDEDOR DE LA PIEDRA, QUE LATE COMO UN CORAZON (BLEND_ADD)."""

    latido = abs(math.sin(tiempo * 1.6)) ** 3
    radio = 80
    capa = pygame.Surface((radio * 2, radio * 2), pygame.SRCALPHA)

    for i, r in enumerate((80, 66, 54)):
        fuerza = int((10 + i * 6) * (0.5 + latido))
        pygame.draw.circle(capa, (fuerza, int(fuerza * 0.6), int(fuerza * 0.25)), (radio, radio), r)

    lienzo.blit(capa, (centro[0] - radio, centro[1] - radio), special_flags=pygame.BLEND_ADD)


def dibujar_polvo(lienzo: pygame.Surface, tiempo: float) -> None:

    for i in range(10):
        x = 420 + (i * 23 + int(tiempo * 3)) % 200
        y = 130 + (i * 31) % 180 + int(math.sin(tiempo + i) * 5)
        lienzo.set_at((x, y), (110, 100, 90))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fondo" not in CAPAS:
        CAPAS["fondo"] = crear_fondo()

    tiempo = pygame.time.get_ticks() / 1000
    temblor = (int(math.sin(tiempo * 3) * 1.5), int(math.cos(tiempo * 2.3) * 1.5))
    centro = (CENTRO[0] + temblor[0], CENTRO[1] + temblor[1])

    lienzo = CAPAS["fondo"].copy()

    dibujar_tibieza(lienzo, centro, tiempo)
    dibujar_polvo(lienzo, tiempo)
    dibujar_estrella(lienzo, centro, tiempo)
    piedra.dibujar_piedra(lienzo, centro[0], centro[1], RADIO_AGUJERO, BORDE, 0)
    vista_piedra.dibujar_mano(lienzo, centro)

    mostrar(ventana, lienzo)
