"""FONDO DIBUJADO CON CODIGO: UNA TACITA QUE CASI SE CAE. EL CORAZON LATE A MIL.

La fiesta de te encima del pozo (te_pozo.py), mas de cerca. Coraline toco
el mantel con la punta de la bota para probarlo y una tacita se ladea en la
orilla, a punto de caer en el agujero escondido. Coraline la detiene con
la mano, muy despacito, mientras un corazon enorme le late encima. Se usa
en cap13_r02.

Lo que se mueve: la tacita que se tambalea, el corazon que late fuerte, la
bota que se retira, el pasto que se mece y las munecas.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, mostrar
from interfaz.fondos import te_pozo
from interfaz.fondos import jardin_pozo
from interfaz.fondos import pozo_ramas
from interfaz.fondos import detalles_ramas
from interfaz.fondos import partes_ramas

Y_PISO = te_pozo.Y_PISO
TACITA = (586, 288)

CAMARA_X = 160
CAMARA_Y = 110
CAMARA_ANCHO = 460

CAPAS = {}


def crear_fijo() -> pygame.Surface:

    """LA FIESTA DE TE SIN LA TACITA ROSA (ESA SE DIBUJA APARTE, TAMBALEANDOSE)."""

    lienzo = pygame.Surface((ANCHO, ALTO))
    jardin_pozo.dibujar_cielo(lienzo, "tarde")
    jardin_pozo.dibujar_prado(lienzo, "tarde")
    jardin_pozo.dibujar_pozo(lienzo, te_pozo.POZO, te_pozo.ANCHO_POZO, "mantel")
    for x, y, color in te_pozo.TACITAS:
        if (x, y) != (582, 287):
            jardin_pozo.dibujar_tacita(lienzo, x, y, color)
    te_pozo.dibujar_muneca(lienzo, 612, Y_PISO + 16, (120, 150, 210), (150, 90, 50))
    te_pozo.dibujar_muneca(lienzo, 488, Y_PISO + 6, (230, 160, 90), (240, 200, 90))
    pozo_ramas.coraline_brazo(lienzo, 530, Y_PISO + 12, True, (TACITA[0] - 10, TACITA[1] - 8))
    return lienzo


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000
    lienzo = CAPAS["fijo"].copy()

    # LA BOTA QUE TOCO EL MANTEL Y SE RETIRA
    retira = int((math.sin(tiempo * 2) + 1) * 3)
    pygame.draw.rect(lienzo, (16, 12, 22), (540 - retira, Y_PISO + 4, 14, 9))
    pygame.draw.rect(lienzo, (240, 200, 56), (541 - retira, Y_PISO + 5, 12, 7))

    # LA TACITA LADEADA QUE SE TAMBALEA
    capa = pygame.Surface((20, 16), pygame.SRCALPHA)
    jardin_pozo.dibujar_tacita(capa, 9, 12, (230, 150, 170))
    capa = pygame.transform.rotate(capa, -18 + math.sin(tiempo * 9) * 8)
    lienzo.blit(capa, (TACITA[0] - capa.get_width() // 2, TACITA[1] - capa.get_height() + 4))
    lienzo.set_at((TACITA[0] + 6, TACITA[1] - 9), (250, 250, 255))

    jardin_pozo.dibujar_pasto_alto(lienzo, tiempo, 360, 440, Y_PISO + 24)

    zoom = detalles_ramas.camara(lienzo, CAMARA_X, CAMARA_Y, CAMARA_ANCHO)

    late = 2 + int(abs(math.sin(tiempo * 7)) * 2)
    detalles_ramas.corazon(zoom, 520 - late * 3, 130 - late * 3, (230, 60, 80), late)
    for k in range(2):
        detalles_ramas.ondas(zoom, (520, 130), tiempo * 3, (240, 120, 130), k == 0, 2, 0.7)

    partes_ramas.orillas(zoom)
    mostrar(ventana, zoom)
