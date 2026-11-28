"""FONDO DIBUJADO CON CODIGO: "ES EL DEPARTAMENTO VACIO. NO HAY NADA NI NADIE AHI".

El salon con la puerta abierta a los ladrillos (ladrillos_partes.py). La
mama explica que del otro lado esta el departamento en venta que nadie ha
querido comprar: en su globo, una casita oscura con un letrero de "SE VENDE"
y telaranas. Coraline no se queda convencida: un signo de pregunta sobre su
cabeza. Se usa en cap01_r22.

Lo que se mueve: el letrero que se mece en el globo, el signo de pregunta,
el polvo del salon.
"""

import math

import pygame

from interfaz.fondos.pintura import capa_vacia, pegar_con_contorno, mostrar
from interfaz.fondos import salon_puerta
from interfaz.fondos import detalles_ramas
from interfaz.fondos import ladrillos_partes

GLOBO = (520, 104)
CABEZA_CORALINE = (ladrillos_partes.X_CORALINE + 4, ladrillos_partes.Y_PISO + 4 - 92)

CAPAS = {}


def dibujar_departamento(lienzo: pygame.Surface, tiempo: float) -> None:

    """EL GLOBO (A TAMANO NORMAL, ES MAS ANCHO): CASITA GRIS CON LETRERO "SE VENDE" QUE SE MECE."""

    rect = pygame.Rect(0, 0, 70, 44)
    rect.center = GLOBO
    detalles_ramas.burbuja(lienzo, rect, ladrillos_partes.BOCA_MAMA)

    x, y = rect.x + 18, rect.centery + 2
    capa = capa_vacia()
    pygame.draw.rect(capa, (110, 110, 120), (x - 10, y - 6, 20, 16))
    pygame.draw.polygon(capa, (70, 70, 80), [(x - 12, y - 6), (x, y - 15), (x + 12, y - 6)])
    pygame.draw.rect(capa, (30, 30, 36), (x - 3, y + 2, 6, 8))
    pegar_con_contorno(lienzo, capa)
    pygame.draw.line(lienzo, (200, 200, 206), (x + 6, y - 6), (x + 10, y - 2))

    mece = int(math.sin(tiempo * 2) * 2)
    letrero = pygame.Rect(rect.x + 34, rect.y + 10 + mece, 30, 16)
    pygame.draw.line(lienzo, (120, 90, 60), (letrero.centerx, letrero.bottom), (letrero.centerx, rect.bottom - 6), 2)
    pygame.draw.rect(lienzo, (240, 230, 200), letrero)
    pygame.draw.rect(lienzo, (120, 90, 60), letrero, 1)
    detalles_ramas.letras(lienzo, "SE", letrero.x + 3, letrero.y + 2, (200, 50, 60))
    detalles_ramas.letras(lienzo, "VENDE", letrero.x + 3, letrero.y + 9, (200, 50, 60))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = ladrillos_partes.crear_salon()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()
    salon_puerta.dibujar_polvo(lienzo, tiempo)
    dibujar_departamento(lienzo, tiempo)

    if tiempo % 4 > 1.5:
        brinco = int(abs(math.sin(tiempo * 3)) * 2)
        detalles_ramas.letras(lienzo, "?", CABEZA_CORALINE[0] - 2, CABEZA_CORALINE[1] - 16 - brinco, (250, 240, 220), 2)

    mostrar(ventana, lienzo)
