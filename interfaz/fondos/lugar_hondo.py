"""FONDO DIBUJADO CON CODIGO: "LAS COSAS MALAS SE VAN POR DONDE VINIERON... O POR UN LUGAR MUY HONDO".

La sala de las actrices (sala_actrices.py), con su papel tapiz, sus cuadros
y su lampara. La senorita Forcible, con la taza en la mano, le da un
consejo con mucho misterio (la lampara titubea). Coraline la escucha y
piensa en el pozo: en su nube, el pozo viejo del prado con su boca negra
que se hace mas y mas honda. Se usa en cap13_r09.

Lo que se mueve: la nube con el pozo que se hunde en espiral, los ojos de
la senorita Forcible, el vapor del te y la lampara que titubea.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, COLOR_CONTORNO, capa_vacia, pegar_con_contorno, orillas_oscuras, mostrar
from interfaz.fondos import personajes
from interfaz.fondos import sala_actrices
from interfaz.fondos import jardin_pozo
from interfaz.fondos import detalles_ramas
from interfaz.fondos import partes_ramas

Y_PISO = sala_actrices.Y_PISO
X_FORCIBLE = 566
X_CORALINE = 464
NUBE = pygame.Rect(410, 96, 92, 66)

CAPAS = {}


def crear_fijo() -> pygame.Surface:

    lienzo = pygame.Surface((ANCHO, ALTO))
    sala_actrices.dibujar_sala(lienzo)
    sala_actrices.dibujar_luces(lienzo)

    capa = capa_vacia()
    personajes.dibujar_forcible(capa, X_FORCIBLE, "taza", False)
    pegar_con_contorno(lienzo, capa)

    personajes.dibujar_coraline_chica(lienzo, X_CORALINE, Y_PISO, True)
    orillas_oscuras(lienzo)
    return lienzo


def dibujar_nube(lienzo: pygame.Surface, tiempo: float) -> None:

    """EL POZO EN LA NUBE: UN ARO DE PIEDRAS Y UNA ESPIRAL OSCURA QUE GIRA HACIA ADENTRO."""

    detalles_ramas.nube(lienzo, NUBE, (X_CORALINE, Y_PISO - 92))
    centro = (NUBE.centerx, NUBE.centery + 4)
    jardin_pozo.dibujar_pozo(lienzo, centro, 44, "abierto")
    for k in range(10):
        angulo = tiempo * 2 + k * 0.6
        r = 12 - k
        if r < 1:
            break
        lienzo.set_at((centro[0] + int(math.cos(angulo) * r), centro[1] - 3 + int(math.sin(angulo) * r * 0.35)), (60, 60, 80))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000
    lienzo = CAPAS["fijo"].copy()

    if math.sin(tiempo * 9) > 0.85:
        detalles_ramas.oscurecer(lienzo, (10, 0, 10, 50))

    personajes.dibujar_ojos_forcible(lienzo, X_FORCIBLE, tiempo, "taza", False)
    taza = personajes.taza_forcible(X_FORCIBLE)
    for k in range(2):
        sube = (tiempo * 0.6 + k * 0.5) % 1
        lienzo.set_at((taza[0] + k * 3, taza[1] - 6 - int(sube * 10)), (240, 236, 230))

    dibujar_nube(lienzo, tiempo)
    partes_ramas.globo_con_letras(lienzo, (X_FORCIBLE + 6, 98), "MUY HONDO...", (X_FORCIBLE, 120), False, escala=2)

    mostrar(ventana, lienzo)
