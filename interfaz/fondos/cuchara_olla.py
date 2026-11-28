"""FONDO DIBUJADO CON CODIGO: DETRAS DE LOS LADRILLOS, UNA CUCHARA CONTRA UNA OLLA.

El salon de la puerta pequena (salon_partes.py) en penumbra y de cerca (al
doble): de dia la puerta tallada era chiquita; ahora parece mas grande.
Coraline pega la oreja a la madera y del otro lado, donde solo deberia haber
ladrillos, se oye muy bajito "TIN... TIN..." (una cuchara contra una olla),
en ondas pequenitas. Se usa en cap03_r15.

Lo que se mueve: los "TIN" que aparecen y se desvanecen, las ondas que salen
de la puerta, y una lucecita calida que asoma por la cerradura.
"""

import math

import pygame

from interfaz.fondos.pintura import mostrar
from interfaz.fondos import personajes
from interfaz.fondos import detalles_ramas
from interfaz.fondos import partes_ramas
from interfaz.fondos import salon_partes

Y_PISO = salon_partes.Y_PISO
PUERTA = salon_partes.PUERTA
X_CORALINE = PUERTA.x - 12
ACERCAMIENTO = (236, 150)

CAPAS = {}


def crear_fijo() -> pygame.Surface:

    lienzo = salon_partes.crear_salon(90, False)
    personajes.dibujar_coraline_chica(lienzo, X_CORALINE, Y_PISO, True)

    return lienzo


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    cerradura = (PUERTA.x + 10, PUERTA.centery)
    if math.sin(tiempo * 1.3) > 0:
        detalles_ramas.luz(lienzo, cerradura, 8, (255, 210, 140), 60)

    detalles_ramas.ondas(lienzo, (PUERTA.centerx, PUERTA.y + 30), tiempo, (230, 220, 200), True, 2, 0.8)

    for i in range(2):
        fase = (tiempo * 0.6 + i * 0.5) % 1
        if fase < 0.6:
            capa = pygame.Surface((14, 7), pygame.SRCALPHA)
            detalles_ramas.letras(capa, "TIN", 1, 1, (240, 230, 210, 255))
            capa.set_alpha(int(255 * (1 - fase / 0.6)))
            lienzo.blit(capa, (PUERTA.right + 4 + i * 8, PUERTA.y + 10 - int(fase * 14) + i * 10))

    mostrar(ventana, partes_ramas.acercar(lienzo, ACERCAMIENTO[0], ACERCAMIENTO[1]))
