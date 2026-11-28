"""FONDO DIBUJADO CON CODIGO: UN TRATO POR LOS GUANTES... "SON PARA PAYASOS".

La tienda de ropa (tienda_partes.py). Coraline propone un trato: en su globo,
dos manos que se dan un apreton junto a una escuela sin quejas. La mama
sonrie por primera vez en el dia (corazoncito), pero niega con la cabeza: en
su globo, una nariz roja de payaso. Se usa en cap03_r08.

Lo que se mueve (ciclo de 7 s): el globo de Coraline, la sonrisa de la mama,
el globo del payaso con rayitas de "no"; brillo de los guantes y lampara.
"""

import math

import pygame

from interfaz.fondos.pintura import capa_vacia, pegar_con_contorno, mostrar
from interfaz.fondos import personajes
from interfaz.fondos import tienda_ropa
from interfaz.fondos import detalles_ramas
from interfaz.fondos import cocina_ramas
from interfaz.fondos import tienda_partes

X_MAMA = tienda_ropa.X_MAMA
CABEZA_CORALINE = (tienda_partes.X_CORALINE + 4, tienda_partes.Y_PISO - 92)

CAPAS = {}


def dibujar_apreton(lienzo: pygame.Surface, x: int, y: int) -> None:

    capa = capa_vacia()
    pygame.draw.ellipse(capa, personajes.AZUL_OSCURO, (x - 10, y - 4, 12, 8))
    pygame.draw.ellipse(capa, (232, 190, 160), (x - 2, y - 4, 12, 8))
    pygame.draw.line(capa, personajes.AMARILLO, (x - 16, y + 2), (x - 10, y), 3)
    pygame.draw.line(capa, (226, 214, 190), (x + 16, y + 2), (x + 10, y), 3)
    pegar_con_contorno(lienzo, capa)


def dibujar_payaso(lienzo: pygame.Surface, x: int, y: int) -> None:

    pygame.draw.circle(lienzo, (240, 236, 230), (x, y), 8)
    pygame.draw.circle(lienzo, (220, 40, 50), (x, y + 1), 3)
    pygame.draw.arc(lienzo, (200, 40, 60), (x - 5, y - 1, 10, 8), 3.4, 6.0)
    pygame.draw.rect(lienzo, (40, 40, 50), (x - 4, y - 4, 2, 2))
    pygame.draw.rect(lienzo, (40, 40, 50), (x + 2, y - 4, 2, 2))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = tienda_partes.crear_tienda(X_MAMA)

    tiempo = pygame.time.get_ticks() / 1000
    fase = tiempo % 7

    lienzo = CAPAS["fijo"].copy()
    tienda_ropa.dibujar_brillo_guantes(lienzo, tiempo)
    tienda_ropa.dibujar_lampara_fallando(lienzo, tiempo)

    if fase < 3:
        cocina_ramas.globo_dibujo(lienzo, (480, 140), 26, 14, dibujar_apreton, CABEZA_CORALINE)
    elif fase < 4:
        detalles_ramas.corazon(lienzo, X_MAMA - 10, tienda_partes.Y_PISO - 160, (240, 120, 150), 2)
    else:
        cocina_ramas.globo_dibujo(lienzo, (540, 96), 20, 20, dibujar_payaso, tienda_partes.boca_mama(X_MAMA))
        lado = 1 if math.sin(tiempo * 10) > 0 else -1
        x, y = tienda_partes.boca_mama(X_MAMA)
        pygame.draw.arc(lienzo, (240, 230, 220), (x - 4 + lado * 16, y - 20, 8, 10), 1.2, 2.0)

    mostrar(ventana, lienzo)
