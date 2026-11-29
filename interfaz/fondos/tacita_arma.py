"""FONDO DIBUJADO CON CODIGO: UNA TACITA DE PLASTICO COMO ARMA. UN POCO TONTA, UN POCO VALIENTE.

De cerca, junto al pozo con el mantel (te_pozo.py). Coraline esta de pie
y aprieta una tacita de plastico en alto, como si fuera una espada; tiene
cara de decidida pero una gotita de "me siento un poco tonta". Alrededor,
chispitas de valor. Atras, el mantel con las tacitas y una muneca que la
mira. Se usa en cap13_r12.

Lo que se mueve: la tacita que tiembla en su mano, las chispitas, la gotita
y el pasto que se mece.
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
X_CORALINE = 500
MANO = (X_CORALINE + 18, Y_PISO - 72)

CAMARA_X = 296
CAMARA_Y = 196
CAMARA_ANCHO = 260

CAPAS = {}


def crear_fijo() -> pygame.Surface:

    lienzo = pygame.Surface((ANCHO, ALTO))
    jardin_pozo.dibujar_cielo(lienzo, "tarde")
    jardin_pozo.dibujar_prado(lienzo, "tarde")
    jardin_pozo.dibujar_pozo(lienzo, te_pozo.POZO, te_pozo.ANCHO_POZO, "mantel")
    for x, y, color in te_pozo.TACITAS[:3]:
        jardin_pozo.dibujar_tacita(lienzo, x, y, color)
    te_pozo.dibujar_muneca(lienzo, 612, Y_PISO + 16, (120, 150, 210), (150, 90, 50))
    pozo_ramas.coraline_brazo(lienzo, X_CORALINE, Y_PISO + 10, True, MANO)
    return lienzo


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000
    lienzo = CAPAS["fijo"].copy()
    jardin_pozo.dibujar_pasto_alto(lienzo, tiempo, 330, 460, Y_PISO + 24)

    tiembla = int(math.sin(tiempo * 18))
    jardin_pozo.dibujar_tacita(lienzo, MANO[0] + 2 + tiembla, MANO[1] - 2, (150, 200, 150))

    zoom = detalles_ramas.camara(lienzo, CAMARA_X, CAMARA_Y, CAMARA_ANCHO)
    escala = 640 / CAMARA_ANCHO
    centro = (int((MANO[0] - CAMARA_X) * escala), int((MANO[1] - 6 - CAMARA_Y) * escala))
    partes_ramas.chispas(zoom, centro, 30, tiempo, (255, 240, 150), 8)

    gota = (tiempo % 2.4) / 2.4
    if gota < 0.7:
        detalles_ramas.gotita(zoom, int((X_CORALINE - 14 - CAMARA_X) * escala), int((Y_PISO - 76 - CAMARA_Y) * escala) + int(gota * 10))

    partes_ramas.orillas(zoom)
    mostrar(ventana, zoom)
