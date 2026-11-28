"""FONDO DIBUJADO CON CODIGO: EN LA NIEBLA, LOS ARBOLES APARECEN Y DESAPARECEN.

El jardin con niebla de regreso_niebla.py, pero mas blanco: Coraline siguio
de largo sin contestarle a la vecina y la niebla esta tan espesa que el
jardin parece no tener fin. Los arboles se dibujan y se borran solos, como
si alguien los fuera borrando. Atras se oyen todavia los ladridos ("GUAU")
de los perros. Se usa en cap02_r01.

Lo que se mueve: tres arboles que aparecen y se borran a destiempo, la
niebla que corre (la de niebla_spink.py) y los ladridos que se alejan.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, capa_vacia, pegar_con_contorno, mostrar
from interfaz.fondos import regreso_niebla
from interfaz.fondos import niebla_spink
from interfaz.fondos import sala_actrices
from interfaz.fondos import detalles_ramas
from interfaz.fondos import partes_ramas

Y_PISO = regreso_niebla.Y_PISO
X_CORALINE = 470
ARBOLES = [(430, 0.0), (548, 2.0), (612, 4.0)]

CAPAS = {}


def crear_capas() -> None:

    lienzo = pygame.Surface((ANCHO, ALTO))
    regreso_niebla.dibujar_paisaje(lienzo)
    detalles_ramas.oscurecer(lienzo, (230, 232, 236, 120))
    sala_actrices.dibujar_coraline(lienzo, X_CORALINE)
    partes_ramas.orillas(lienzo)
    CAPAS["fijo"] = lienzo

    capa = capa_vacia()
    x = 40
    pygame.draw.rect(capa, (70, 70, 74), (x - 3, Y_PISO - 60, 6, 60))
    pygame.draw.line(capa, (70, 70, 74), (x, Y_PISO - 40), (x - 14, Y_PISO - 56), 3)
    pygame.draw.line(capa, (70, 70, 74), (x, Y_PISO - 46), (x + 12, Y_PISO - 62), 3)
    pygame.draw.circle(capa, (90, 96, 92), (x, Y_PISO - 76), 22)
    arbol = capa_vacia()
    pegar_con_contorno(arbol, capa)
    CAPAS["arbol"] = arbol.subsurface(pygame.Rect(0, 0, 80, ALTO)).copy()


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        crear_capas()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    for x, desfase in ARBOLES:
        alfa = int(max(0.0, math.sin((tiempo + desfase) * 0.8)) * 200)
        if alfa > 10:
            arbol = CAPAS["arbol"].copy()
            arbol.set_alpha(alfa)
            lienzo.blit(arbol, (x - 40, 0))

    niebla_spink.dibujar_niebla(lienzo, tiempo)

    for i in range(2):
        fase = (tiempo * 0.4 + i * 0.5) % 1
        capa = pygame.Surface((40, 10), pygame.SRCALPHA)
        detalles_ramas.letras(capa, "GUAU", 1, 1, (90, 90, 100, 255), 2)
        capa.set_alpha(int(200 * (1 - fase)))
        lienzo.blit(capa, (420 + i * 30 - int(fase * 20), 210 - int(fase * 20)))

    mostrar(ventana, lienzo)
