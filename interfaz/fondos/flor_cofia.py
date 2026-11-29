"""FONDO DIBUJADO CON CODIGO: "TU TAMPOCO TIENES QUE JUGAR LIMPIO". UNA FLOR EN EL PELO.

El prado del sueno (picnic_prado.py), mas de cerca. La nina de la cofia
flota junto a Coraline y le pone una florecita en el pelo; los otros dos
ninos miran desde el mantel. La otra madre nunca jugo limpio: en la nube
de la nina, una balanza chueca. Se usa en cap12_r03.

Lo que se mueve: la flor que brilla, las chispitas, los ninos que flotan,
la balanza que se ladea y los petalos del aire.
"""

import math

import pygame

from interfaz.fondos.pintura import mostrar
from interfaz.fondos import personajes
from interfaz.fondos import picnic_prado
from interfaz.fondos import casa_ramas
from interfaz.fondos import detalles_ramas
from interfaz.fondos import partes_ramas

Y_PISO = picnic_prado.Y_PISO
X_CORALINE = 470
FLOR = (X_CORALINE + 10, Y_PISO - 84)
NUBE = pygame.Rect(500, 108, 60, 44)

CAMARA_X = 200
CAMARA_Y = 92
CAMARA_ANCHO = 400


def dibujar_flor(lienzo: pygame.Surface, tiempo: float) -> None:

    x, y = FLOR
    for k in range(5):
        angulo = k / 5 * math.pi * 2 + tiempo * 0.3
        pygame.draw.circle(lienzo, (250, 240, 250), (x + int(math.cos(angulo) * 3), y + int(math.sin(angulo) * 3)), 2)
    pygame.draw.circle(lienzo, (250, 200, 80), (x, y), 2)
    partes_ramas.chispas(lienzo, (x, y), 8, tiempo, (255, 250, 220), 4)


def dibujar_balanza(lienzo: pygame.Surface, tiempo: float) -> None:

    """UNA BALANZA CHUECA: LA OTRA MADRE NUNCA JUGO LIMPIO."""

    detalles_ramas.nube(lienzo, NUBE, (X_CORALINE + 36, Y_PISO - 100))
    x, y = NUBE.centerx, NUBE.centery - 4
    ladeo = 6 + int(math.sin(tiempo * 2) * 2)
    tinta = detalles_ramas.COLOR_TINTA
    pygame.draw.line(lienzo, tinta, (x, y - 6), (x, y + 12), 2)
    pygame.draw.line(lienzo, tinta, (x - 16, y - ladeo), (x + 16, y + ladeo), 2)
    pygame.draw.arc(lienzo, tinta, (x - 22, y - ladeo, 12, 8), math.pi, 2 * math.pi, 2)
    pygame.draw.arc(lienzo, tinta, (x + 10, y + ladeo, 12, 8), math.pi, 2 * math.pi, 2)
    pygame.draw.circle(lienzo, (30, 26, 30), (x + 16, y + ladeo + 2), 3)


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    tiempo = pygame.time.get_ticks() / 1000

    prado = casa_ramas.prado()
    picnic_prado.dibujar_petalos(prado, tiempo)
    casa_ramas.nino(prado, "capa", 548, Y_PISO - 94, tiempo)
    casa_ramas.nino(prado, "pequeno", 592, Y_PISO - 104, tiempo)
    personajes.dibujar_coraline_chica(prado, X_CORALINE, Y_PISO + 4, True)
    casa_ramas.nino(prado, "cofia", X_CORALINE + 34, Y_PISO - 100, tiempo)
    dibujar_flor(prado, tiempo)
    dibujar_balanza(prado, tiempo)

    lienzo = detalles_ramas.camara(prado, CAMARA_X, CAMARA_Y, CAMARA_ANCHO)
    mostrar(ventana, lienzo)
