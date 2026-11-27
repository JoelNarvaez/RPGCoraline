"""FONDO DIBUJADO CON CODIGO: DESAYUNO PARA UNA.

La otra cocina (otra_cocina.py) en la mañana, vacia: no hay nadie. En la
mesa esta servido el desayuno favorito de Coraline, para una sola persona
(la torre de hot cakes con miel y el chocolate de desayuno_otra_madre.py) y
un vaso de jugo tan frio que el vidrio esta sudando. La silla de enfrente
esta vacia. Coraline lo mira desde la puerta, con la bata puesta.
Se usa en cap06_r07.

Lo que se mueve: la miel que escurre, el vapor del chocolate, las gotitas
frias del vaso y un brillo que pasa por la mesa.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, brillo, orillas_oscuras, mostrar
from interfaz.fondos import otra_cocina
from interfaz.fondos import desayuno_otra_madre
from interfaz.fondos import sala_actrices
from interfaz.fondos import detalles_ramas

Y_PISO = otra_cocina.Y_PISO
X_MESA = otra_cocina.X_MESA
X_CORALINE = 444
JUGO = (X_MESA + 34, 236)

CAPAS = {}


def dibujar_jugo(lienzo: pygame.Surface) -> None:

    """UN VASO ALTO DE JUGO DE NARANJA, CON EL VIDRIO EMPAÑADO DE FRIO."""

    x, y = JUGO
    pygame.draw.rect(lienzo, detalles_ramas.COLOR_CONTORNO, (x - 5, y - 18, 10, 19))
    pygame.draw.rect(lienzo, (230, 240, 250), (x - 4, y - 17, 8, 17))
    pygame.draw.rect(lienzo, (250, 160, 40), (x - 4, y - 13, 8, 13))
    pygame.draw.line(lienzo, (255, 220, 140), (x - 3, y - 12), (x - 3, y - 2))


def dibujar_silla_vacia(lienzo: pygame.Surface) -> None:

    """LA SILLA DEL OTRO LADO DE LA MESA, SIN NADIE."""

    x = X_MESA + 64
    pygame.draw.rect(lienzo, (120, 70, 50), (x - 10, Y_PISO - 36, 26, 5))
    pygame.draw.rect(lienzo, (120, 70, 50), (x + 12, Y_PISO - 84, 4, 50))
    pygame.draw.rect(lienzo, (140, 84, 60), (x - 2, Y_PISO - 84, 18, 4))
    for dx in (-8, 14):
        pygame.draw.line(lienzo, (96, 56, 40), (x + dx, Y_PISO - 32), (x + dx, Y_PISO), 3)


def crear_fijo() -> pygame.Surface:

    lienzo = pygame.Surface((ANCHO, ALTO))

    otra_cocina.dibujar_cocina(lienzo)
    detalles_ramas.contorno(lienzo, dibujar_silla_vacia)
    desayuno_otra_madre.dibujar_mesa_desayuno(lienzo)
    dibujar_jugo(lienzo)

    detalles_ramas.dibujar_sprite(lienzo, detalles_ramas.sprite_bata(True), X_CORALINE, Y_PISO)

    brillo(lienzo, (447, 104), 120, (255, 230, 180), 50)
    brillo(lienzo, (X_MESA, 230), 60, (255, 240, 200), 30)
    orillas_oscuras(lienzo)

    return lienzo


def dibujar_gotitas(lienzo: pygame.Surface, tiempo: float) -> None:

    """GOTITAS DE FRIO QUE RESBALAN POR EL VASO Y UN VAHO AZULITO ENCIMA."""

    x, y = JUGO

    for i in range(3):
        fase = (tiempo * 0.4 + i / 3) % 1
        lienzo.set_at((x - 3 + i * 3, y - 16 + int(fase * 14)), (200, 230, 255))

    for i in range(2):
        dy = int(math.sin(tiempo * 2 + i) * 2)
        pygame.draw.line(lienzo, (170, 210, 250), (x - 3 + i * 5, y - 24 + dy), (x - 2 + i * 5, y - 28 + dy))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    desayuno_otra_madre.dibujar_miel(lienzo, tiempo)
    sala_actrices.dibujar_vapor(lienzo, desayuno_otra_madre.CHOCOLATE[0], desayuno_otra_madre.CHOCOLATE[1] - 12, tiempo)
    dibujar_gotitas(lienzo, tiempo)

    mostrar(ventana, lienzo)
