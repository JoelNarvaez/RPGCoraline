"""FONDO DIBUJADO CON CODIGO: EL OTRO CUARTO, VACIO Y SIN ESTRELLITAS.

El cuarto de otro_cuarto.py, pero ya no queda nada: las repisas vacias con
la marca del polvo donde estaban los juguetes, el papel tapiz sin estrellas
(solo manchitas claras donde estuvieron), la marca redonda del tapete en el
piso y la puerta abierta a un pasillo oscuro. Coraline mira alrededor. Se usa
en cap09_r02.

Lo que se mueve: de vez en cuando una estrellita aparece un momento en una
de las manchas y se apaga (un recuerdo), el polvo flota y Coraline tiene la
gotita de nervios.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, degradado, mezclar, mostrar
from interfaz.fondos import otro_cuarto
from interfaz.fondos import personajes
from interfaz.fondos import detalles_ramas
from interfaz.fondos import partes_ramas

Y_PISO = otro_cuarto.Y_PISO
PUERTA = otro_cuarto.PUERTA
X_CORALINE = 470

# DONDE ESTABAN LAS ESTRELLITAS (LAS MISMAS POSICIONES QUE EN otro_cuarto.py)
MANCHAS = []
for y in range(16, 260, 26):
    for x in range(6 + (y // 26 % 2) * 13, ANCHO, 26):
        MANCHAS.append((x, y))

CAPAS = {}


def crear_fijo() -> pygame.Surface:

    lienzo = pygame.Surface((ANCHO, ALTO))
    pared = mezclar(otro_cuarto.COLOR_PARED, (120, 120, 130), 0.5)
    degradado(lienzo, pygame.Rect(0, 0, ANCHO, Y_PISO), (40, 44, 70), pared, 14)

    # DONDE ESTABAN LAS ESTRELLAS: MANCHITAS UN POCO MAS CLARAS
    for x, y in MANCHAS:
        pygame.draw.rect(lienzo, mezclar(pared, (200, 200, 210), 0.18), (x - 2, y - 2, 5, 5))

    # LA PUERTA, ABIERTA A UN PASILLO OSCURO (Y AL FONDO, LA PUERTA DEL SOTANO)
    pygame.draw.rect(lienzo, (70, 50, 46), PUERTA.inflate(8, 4).move(0, -2))
    degradado(lienzo, PUERTA, (40, 34, 46), (20, 16, 24), 6)
    pygame.draw.rect(lienzo, (60, 44, 40), (PUERTA.centerx - 8, PUERTA.y + 40, 16, PUERTA.height - 40))
    pygame.draw.rect(lienzo, (10, 8, 12), (PUERTA.centerx - 5, PUERTA.y + 46, 10, PUERTA.height - 46))

    # REPISAS VACIAS CON LA MARCA DE POLVO DE LO QUE HABIA
    for y in [120, 168]:
        pygame.draw.rect(lienzo, (130, 100, 76), (410, y, 150, 5))
        for x, ancho in [(416, 16), (444, 14), (472, 32), (520, 20)]:
            pygame.draw.rect(lienzo, mezclar(pared, (40, 40, 50), 0.3), (x, y - 1, ancho, 1))

    # PISO Y LA MARCA DEL TAPETE QUE YA NO ESTA
    pygame.draw.rect(lienzo, (96, 72, 58), (0, Y_PISO, ANCHO, ALTO - Y_PISO))
    pygame.draw.ellipse(lienzo, (110, 86, 70), (400, 296, 200, 46), 2)

    personajes.dibujar_coraline_chica(lienzo, X_CORALINE, Y_PISO, True)
    partes_ramas.orillas(lienzo)

    return lienzo


def dibujar_recuerdo(lienzo: pygame.Surface, tiempo: float) -> None:

    """UNA ESTRELLITA SE PRENDE UN MOMENTO EN UNA MANCHA Y SE APAGA (CADA 1.5 s OTRA)."""

    turno = int(tiempo / 1.5)
    x, y = MANCHAS[(turno * 37) % len(MANCHAS)]
    fase = (tiempo % 1.5) / 1.5
    fuerza = math.sin(fase * math.pi)
    color = mezclar((80, 90, 130), (240, 210, 110), fuerza)

    pygame.draw.line(lienzo, color, (x - 2, y), (x + 2, y))
    pygame.draw.line(lienzo, color, (x, y - 2), (x, y + 2))


def dibujar_polvo(lienzo: pygame.Surface, tiempo: float) -> None:

    for i in range(12):
        x = 400 + (i * 29 + int(tiempo * 4)) % 240
        y = 60 + (i * 41) % 230 + int(math.sin(tiempo + i) * 4)
        lienzo.set_at((x, y), (170, 170, 190))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    dibujar_recuerdo(lienzo, tiempo)
    dibujar_recuerdo(lienzo, tiempo + 0.75)
    dibujar_polvo(lienzo, tiempo)
    detalles_ramas.gotita(lienzo, X_CORALINE - 10, Y_PISO - 88)

    mostrar(ventana, lienzo)
