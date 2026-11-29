"""FONDO DIBUJADO CON CODIGO: ENTRE LA HIERBA NO SE VE NADA... PERO SE OYE "TIC, TIC, TIC".

La fiesta de te encima del pozo (te_pozo.py), con una nube que tapa el sol
y deja todo mas oscuro. Coraline voltea hacia la hierba, del lado de la
casa: no se ve nada, pero se oye. Unos "TIC" van saliendo del pasto, uno
detras de otro, cada vez mas cerca del mantel, como unas sobre la tierra.
Coraline pone la mano en la oreja. Se usa en cap13_r11.

Lo que se mueve: los "TIC" que se acercan, la sombra de la nube, el pasto
que se mece y la oreja atenta de Coraline.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, mostrar
from interfaz.fondos import te_pozo
from interfaz.fondos import jardin_pozo
from interfaz.fondos import detalles_ramas
from interfaz.fondos import partes_ramas

Y_PISO = te_pozo.Y_PISO
X_CORALINE = te_pozo.X_CORALINE

CAPAS = {}


def crear_fijo() -> pygame.Surface:

    lienzo = te_pozo.crear_fijo()
    lienzo.fill((170, 170, 190), special_flags=pygame.BLEND_MULT)
    return lienzo


def dibujar_tics(lienzo: pygame.Surface, tiempo: float) -> None:

    """TRES "TIC" QUE APARECEN EN FILA, DESDE LA CASA HACIA EL MANTEL, Y SE BORRAN."""

    for k in range(3):
        fase = (tiempo * 0.9 - k * 0.3) % 1.5
        if fase > 1:
            continue
        x = 330 + k * 40 + int(fase * 6)
        y = Y_PISO + 4 - k * 4
        capa = pygame.Surface((detalles_ramas.ancho_letras("TIC", 2) + 2, 12), pygame.SRCALPHA)
        detalles_ramas.letras(capa, "TIC", 1, 1, (246, 240, 230, 255), 2)
        capa.set_alpha(int(255 * (1 - fase)))
        lienzo.blit(capa, (x, y - int(fase * 8)))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000
    lienzo = CAPAS["fijo"].copy()

    jardin_pozo.dibujar_pasto_alto(lienzo, tiempo, 300, 450, Y_PISO + 24, (60, 90, 50))
    dibujar_tics(lienzo, tiempo)

    # LA OREJA ATENTA: ONDAS QUE LLEGAN A CORALINE DESDE LA IZQUIERDA
    detalles_ramas.ondas(lienzo, (X_CORALINE - 18, Y_PISO - 38), tiempo, (230, 230, 240), False, 3, 0.8)
    if (tiempo % 2) < 1.4:
        detalles_ramas.letras(lienzo, "?", X_CORALINE - 2, Y_PISO - 92, (250, 240, 210), 3)

    partes_ramas.orillas(lienzo)
    mostrar(ventana, lienzo)
