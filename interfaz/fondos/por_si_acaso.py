"""FONDO DIBUJADO CON CODIGO: "POR SI ACASO". LA PIEDRA FRIA EN LA PUERTA.

El pasillo de la planta baja (puerta_vecinas.py) con la puerta de las vecinas
abierta: adentro se ve la luz calida de la sala. La senorita Spink alcanzo a
Coraline en la puerta y le pone en la mano una piedra con un agujero; la
piedra esta fria (le salen cristalitos de escarcha). En su globo: "POR SI
ACASO". Se usa en cap02_r20.

Lo que se mueve: la escarcha de la piedra, el destello del agujero, el globo
y los ojos de Spink; un perrito se asoma por la puerta.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, capa_vacia, pegar_con_contorno, degradado, mostrar
from interfaz.fondos import personajes
from interfaz.fondos import puerta_vecinas
from interfaz.fondos import detalles_ramas
from interfaz.fondos import partes_ramas
from interfaz.fondos import piedra

Y_PISO = puerta_vecinas.Y_PISO
PUERTA = puerta_vecinas.PUERTA
X_SPINK = 562
X_CORALINE = 482
PIEDRA = personajes.mano_spink(X_SPINK, "dar")

CAPAS = {}


def crear_fijo() -> pygame.Surface:

    lienzo = pygame.Surface((ANCHO, ALTO))
    puerta_vecinas.dibujar_pasillo(lienzo)

    # LA PUERTA ABIERTA: SE VE LA SALA CALIDA ADENTRO
    capa = capa_vacia()
    pygame.draw.rect(capa, (70, 40, 34), PUERTA.inflate(8, 4).move(0, -2))
    pegar_con_contorno(lienzo, capa)
    degradado(lienzo, PUERTA, (150, 70, 70), (90, 40, 46), 6)
    pygame.draw.polygon(lienzo, (60, 110, 80), [(PUERTA.right, PUERTA.y), (PUERTA.right + 12, PUERTA.y + 8),
                                                (PUERTA.right + 12, PUERTA.bottom + 4), (PUERTA.right, PUERTA.bottom)])
    detalles_ramas.luz(lienzo, (PUERTA.centerx, PUERTA.centery), 60, (255, 200, 140), 40)

    capa = capa_vacia()
    personajes.dibujar_spink(capa, X_SPINK, "dar")
    pegar_con_contorno(lienzo, capa)

    personajes.dibujar_coraline_chica(lienzo, X_CORALINE, Y_PISO, True)
    piedra.dibujar_piedra(lienzo, PIEDRA[0], PIEDRA[1] - 4, 2, 3, 0)
    partes_ramas.orillas(lienzo)

    return lienzo


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    personajes.dibujar_ojos_spink(lienzo, X_SPINK, tiempo, False)
    partes_ramas.chispas(lienzo, (PIEDRA[0], PIEDRA[1] - 4), 12, tiempo, (220, 240, 255), 8)

    # UN PERRITO SE ASOMA POR LA PUERTA
    asoma = int(max(0.0, math.sin(tiempo * 0.8)) * 10)
    personajes.dibujar_perro(lienzo, PUERTA.x + 4 + asoma, Y_PISO + 26, tiempo, 0)

    if tiempo % 6 > 1:
        partes_ramas.globo_con_letras(lienzo, (528, 140), "POR SI ACASO", (X_SPINK + 1, 192), False, escala=2)

    mostrar(ventana, lienzo)
