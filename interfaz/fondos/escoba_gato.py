"""FONDO DIBUJADO CON CODIGO: CORALINE CORRE AL GATO CON LA ESCOBA... Y EL GATO VUELVE.

El pasillo del espejo (espejo_pasillo.py). Coraline tiene la escoba en las
manos y una venita de enojo, pero el gato ya esta otra vez sentado frente al
espejo, muy digno: por el piso se ven sus huellitas, que vienen desde la
puerta de la cocina. Se usa en cap05_r03.

Lo que se mueve: las huellitas aparecen una por una, la escoba barre de un
lado al otro y el gato mueve la cola tranquilo.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, brillo, orillas_oscuras, mostrar
from interfaz.fondos import espejo_pasillo
from interfaz.fondos import sala_actrices
from interfaz.fondos import personajes
from interfaz.fondos import detalles_ramas

Y_PISO = espejo_pasillo.Y_PISO
X_CORALINE = 470
X_GATO = 570

HUELLAS = [(436, 318), (452, 310), (468, 322), (484, 312), (502, 324), (518, 314), (536, 320), (550, 310)]

CAPAS = {}


def crear_fijo() -> pygame.Surface:

    lienzo = pygame.Surface((ANCHO, ALTO))

    espejo_pasillo.dibujar_pasillo(lienzo)
    espejo_pasillo.dibujar_marco(lienzo)
    espejo_pasillo.dibujar_vidrio(lienzo)
    brillo(lienzo, espejo_pasillo.PUERTA_COCINA.center, 90, (210, 214, 200), 40)

    sala_actrices.dibujar_coraline(lienzo, X_CORALINE, True)
    orillas_oscuras(lienzo)

    return lienzo


def dibujar_escoba(lienzo: pygame.Surface, tiempo: float) -> None:

    """LA ESCOBA EN LAS MANOS DE CORALINE: EL PALO CAFE Y LAS CERDAS DE PAJA QUE BARREN."""

    barre = math.sin(tiempo * 3) * 6
    manos = (X_CORALINE + 10, Y_PISO - 40)
    abajo = (X_CORALINE + 34 + int(barre), Y_PISO - 6)

    pygame.draw.line(lienzo, detalles_ramas.COLOR_CONTORNO, (manos[0] - 6, manos[1] - 18), abajo, 5)
    pygame.draw.line(lienzo, (150, 100, 60), (manos[0] - 6, manos[1] - 18), abajo, 3)

    cerdas = [(abajo[0] - 8, abajo[1] - 4), (abajo[0] + 6, abajo[1] - 6), (abajo[0] + 14, abajo[1] + 6), (abajo[0] - 6, abajo[1] + 6)]
    pygame.draw.polygon(lienzo, detalles_ramas.COLOR_CONTORNO, cerdas)
    pygame.draw.polygon(lienzo, (226, 190, 100), [(x, y) for x, y in cerdas], 0)
    for i in range(4):
        pygame.draw.line(lienzo, (190, 150, 70), (abajo[0] - 4 + i * 4, abajo[1] - 3), (abajo[0] - 3 + i * 5, abajo[1] + 5))


def dibujar_huellas(lienzo: pygame.Surface, tiempo: float) -> None:

    """LAS HUELLITAS DEL GATO VAN APARECIENDO DESDE LA COCINA HASTA EL ESPEJO."""

    cuantas = int(tiempo * 3) % (len(HUELLAS) + 6)

    for x, y in HUELLAS[:cuantas]:
        pygame.draw.ellipse(lienzo, (60, 46, 40), (x, y, 5, 4))
        for dx in (-1, 2, 5):
            pygame.draw.rect(lienzo, (60, 46, 40), (x + dx, y - 2, 1, 1))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    espejo_pasillo.dibujar_destello(lienzo, tiempo)
    dibujar_huellas(lienzo, tiempo)
    dibujar_escoba(lienzo, tiempo)
    personajes.dibujar_gato(lienzo, X_GATO, Y_PISO + 2, False, tiempo)

    if math.sin(tiempo * 4) > -0.4:
        detalles_ramas.marca_enojo(lienzo, X_CORALINE + 16, Y_PISO - 96)

    mostrar(ventana, lienzo)
