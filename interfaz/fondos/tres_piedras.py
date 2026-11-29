"""FONDO DIBUJADO CON CODIGO: TRES PIEDRAS SOBRE LAS TABLAS. QUE NADA SALGA. NUNCA.

El claro con el pozo tapado de tablas (pozo_tablas.py), al atardecer. Ya
hay dos piedras grandes encima de las tablas; Coraline trae la tercera
cargada sobre la cabeza, con los brazos temblando y gotitas de esfuerzo.
Se usa en cap13_r15.

Lo que se mueve: Coraline que se tambalea con la piedra, las gotitas de
esfuerzo, las luciernagas y el polvito que suelta la piedra.
"""

import math

import pygame

from interfaz.fondos.pintura import capa_vacia, pegar_con_contorno, mostrar
from interfaz.fondos import personajes
from interfaz.fondos import pozo_tablas
from interfaz.fondos import pozo_ramas
from interfaz.fondos import detalles_ramas
from interfaz.fondos import partes_ramas

Y_PISO = pozo_tablas.Y_PISO
POZO = pozo_tablas.POZO
X_CORALINE = POZO[0] + 74

CAPAS = {}


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        lienzo = pozo_ramas.atardecer()
        pozo_ramas.piedra_grande(lienzo, (POZO[0] - 14, POZO[1] - 16), 26)
        pozo_ramas.piedra_grande(lienzo, (POZO[0] + 14, POZO[1] - 14), 22)
        CAPAS["fijo"] = lienzo

    tiempo = pygame.time.get_ticks() / 1000
    lienzo = CAPAS["fijo"].copy()
    pozo_tablas.dibujar_luciernagas(lienzo, tiempo)

    tambalea = int(math.sin(tiempo * 5) * 2)
    x = X_CORALINE + tambalea
    personajes.dibujar_coraline_chica(lienzo, x, Y_PISO + 10, False)

    # LOS DOS BRAZOS ARRIBA SOSTENIENDO LA PIEDRA
    capa = capa_vacia()
    for dx in (-1, 1):
        pygame.draw.line(capa, personajes.CORALINE_COLORES["B"], (x + dx * 12, Y_PISO - 44), (x + dx * 16, Y_PISO - 92), 4)
    pegar_con_contorno(lienzo, capa)
    pozo_ramas.piedra_grande(lienzo, (x, Y_PISO - 100), 34)

    for k in range(2):
        gota = (tiempo * 0.8 + k * 0.5) % 1
        detalles_ramas.gotita(lienzo, x - 16 + k * 32, Y_PISO - 78 + int(gota * 10))

    for k in range(3):
        cae = (tiempo * 1.2 + k / 3) % 1
        lienzo.set_at((x - 10 + k * 10, Y_PISO - 88 + int(cae * 40)), (170, 160, 150))

    mostrar(ventana, lienzo)
