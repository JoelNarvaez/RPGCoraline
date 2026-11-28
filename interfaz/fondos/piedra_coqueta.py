"""FONDO DIBUJADO CON CODIGO: "ESA PIEDRA SIEMPRE FUE MUY COQUETA".

La sala de las actrices (sala_ramas.py), sin la mesita. Las dos vecinas se
ponen coloradas de gusto (cachetes rojos que laten) y la senorita Spink
suspira mirando sus carteles (corazoncitos que suben hacia la pared).
Coraline guarda la piedra en el bolsillo: un destello verde entre sus manos.
Se usa en cap02_r22.

Lo que se mueve: los cachetes, los corazoncitos y los suspiros, el destello
de la piedra y los parpadeos.
"""

import math

import pygame

from interfaz.fondos.pintura import mostrar
from interfaz.fondos import detalles_ramas
from interfaz.fondos import sala_ramas
from interfaz.fondos import piedra

Y_PISO = sala_ramas.Y_PISO
PIEDRA = (sala_ramas.X_CORALINE + 10, Y_PISO - 40)

CAPAS = {}


def crear_fijo() -> pygame.Surface:

    lienzo = sala_ramas.crear_sala("normal", "normal", False, False)
    piedra.dibujar_piedra(lienzo, PIEDRA[0], PIEDRA[1], 2, 3, 0)

    return lienzo


def dibujar_cachetes(lienzo: pygame.Surface, tiempo: float) -> None:

    fuerza = 110 + int((math.sin(tiempo * 2) + 1) * 50)
    capa = pygame.Surface((10, 5), pygame.SRCALPHA)
    pygame.draw.ellipse(capa, (240, 90, 110, fuerza), capa.get_rect())

    for x, y in [(sala_ramas.X_SPINK - 9, 186), (sala_ramas.X_SPINK + 9, 186),
                 (sala_ramas.X_FORCIBLE - 10, 162), (sala_ramas.X_FORCIBLE + 10, 162)]:
        lienzo.blit(capa, (x - 5, y - 2))


def dibujar_corazones(lienzo: pygame.Surface, tiempo: float) -> None:

    """CORAZONCITOS QUE SALEN DE LAS DOS Y SUBEN HACIA LOS CARTELES DE LA PARED."""

    for i in range(4):
        fase = (tiempo * 0.4 + i / 4) % 1
        origen = sala_ramas.X_SPINK if i % 2 else sala_ramas.X_FORCIBLE
        x = origen - 10 - int(fase * 40) + int(math.sin(fase * 8 + i) * 4)
        y = 150 - int(fase * 60)
        capa = pygame.Surface((8, 7), pygame.SRCALPHA)
        detalles_ramas.corazon(capa, 0, 0, (240, 110, 150, int(240 * (1 - fase))))
        lienzo.blit(capa, (x, y))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    sala_ramas.ojos(lienzo, tiempo)
    dibujar_cachetes(lienzo, tiempo)
    dibujar_corazones(lienzo, tiempo)

    if math.sin(tiempo * 2.5) > 0.5:
        for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            pygame.draw.line(lienzo, (200, 255, 230), (PIEDRA[0] + dx * 6, PIEDRA[1] + dy * 6),
                             (PIEDRA[0] + dx * 9, PIEDRA[1] + dy * 9))

    mostrar(ventana, lienzo)
