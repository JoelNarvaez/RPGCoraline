"""FONDO DIBUJADO CON CODIGO: CON SU BATA DE SIEMPRE, CORALINE ENCUENTRA LA PIEDRA.

El otro cuarto en la mañana (cuarto_manana.py), con el sol por la ventana y
el armario abierto. Coraline ya no esta en pijama: se puso su bata vieja
(la pijama pintada de verde, de detalles_ramas.py) y tiene en la mano la
piedra con agujero que encontro en el bolsillo. La ropa nueva sigue en el
armario, brillando, como esperandola. Se usa en cap06_r01.

Lo que se mueve: la piedra brilla suave, las estrellitas del sueter y las
botas naranjas destellan, y el polvo baila en el rayo de sol.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, capa_vacia, pegar_con_contorno, brillo, orillas_oscuras, mostrar
from interfaz.fondos import cuarto_manana
from interfaz.fondos import detalles_ramas

Y_PISO = cuarto_manana.Y_PISO
X_CORALINE = 500
PIEDRA = (X_CORALINE + 16, Y_PISO - 40)

CAPAS = {}


def crear_fijo() -> pygame.Surface:

    lienzo = pygame.Surface((ANCHO, ALTO))

    cuarto_manana.dibujar_pared(lienzo)
    cuarto_manana.dibujar_ventana(lienzo)

    capa = capa_vacia()
    cuarto_manana.dibujar_cama(capa)
    cuarto_manana.dibujar_armario(capa)
    pegar_con_contorno(lienzo, capa)

    detalles_ramas.dibujar_sprite(lienzo, detalles_ramas.sprite_bata(True), X_CORALINE, Y_PISO)

    brillo(lienzo, (cuarto_manana.VENTANA.centerx + 30, 200), 120, cuarto_manana.COLOR_SOL, 40)
    brillo(lienzo, (cuarto_manana.ARMARIO.centerx, 150), 50, (255, 220, 160), 30)
    orillas_oscuras(lienzo)

    return lienzo


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    cuarto_manana.dibujar_polvo(lienzo, tiempo)
    cuarto_manana.dibujar_estrellitas(lienzo, tiempo)
    cuarto_manana.dibujar_destello_botas(lienzo, tiempo)

    # LA PIEDRA CON AGUJERO EN LA MANO, CON UN BRILLO QUE LATE
    fuerza = int(40 + math.sin(tiempo * 2) * 25)
    detalles_ramas.luz(lienzo, PIEDRA, 20, (200, 230, 255), fuerza)
    x, y = PIEDRA
    pygame.draw.circle(lienzo, detalles_ramas.COLOR_CONTORNO, (x, y), 6)
    pygame.draw.circle(lienzo, (120, 170, 160), (x, y), 5)
    pygame.draw.circle(lienzo, (170, 210, 200), (x - 2, y - 2), 2)
    pygame.draw.circle(lienzo, (30, 40, 50), (x + 1, y + 1), 2)

    mostrar(ventana, lienzo)
