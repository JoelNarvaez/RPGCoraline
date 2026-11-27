"""FONDO DIBUJADO CON CODIGO: CORALINE ARRANCA LA SABANA DE UN JALON.

El pasillo del espejo con la sabana de espejo_sabana.py resbalando hacia
abajo: Coraline la jala con fuerza (lineas de movimiento) y el vidrio queda
otra vez a la vista. Desde muy lejos, en el vidrio aparece borrosa la voz de
su papa que dice su nombre: CORALINE... El gato voltea a ver. Se usa en
cap05_r24.

Lo que se mueve: la sabana tiembla mientras cae, el nombre aparece letra por
letra y se desvanece, y el vidrio brilla.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, brillo, orillas_oscuras, mostrar
from interfaz.fondos import espejo_pasillo
from interfaz.fondos import espejo_sabana
from interfaz.fondos import sala_actrices
from interfaz.fondos import personajes
from interfaz.fondos import detalles_ramas

Y_PISO = espejo_pasillo.Y_PISO
VIDRIO = espejo_pasillo.VIDRIO
X_CORALINE = 470
X_GATO = 424
NOMBRE = "CORALINE..."

CAPAS = {}


def crear_fijo() -> pygame.Surface:

    lienzo = pygame.Surface((ANCHO, ALTO))

    espejo_pasillo.dibujar_pasillo(lienzo)
    espejo_pasillo.dibujar_marco(lienzo)
    espejo_pasillo.dibujar_vidrio(lienzo)

    brillo(lienzo, VIDRIO.center, 70, (200, 220, 255), 40)
    orillas_oscuras(lienzo)

    return lienzo


def dibujar_nombre(lienzo: pygame.Surface, tiempo: float) -> None:

    """EL NOMBRE APARECE DENTRO DEL VIDRIO, PALIDO Y TEMBLOROSO, Y LUEGO SE BORRA."""

    fase = tiempo % 6
    letras = min(int(fase * 4), len(NOMBRE))
    alfa = 220 if fase < 4.5 else int(220 * (6 - fase) / 1.5)

    capa = pygame.Surface((VIDRIO.width, 14), pygame.SRCALPHA)
    detalles_ramas.letras(capa, NOMBRE[:letras], 2, 2, (230, 240, 255, 255), 2)
    capa.set_alpha(alfa)

    temblor = int(math.sin(tiempo * 20) * 1)
    lienzo.blit(capa, (VIDRIO.x + 4 + temblor, VIDRIO.y + 30))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    dibujar_nombre(lienzo, tiempo)

    # LA SABANA RESBALANDO, CON CORALINE JALANDOLA DE UNA PUNTA
    caida = 0.85 + math.sin(tiempo * 8) * 0.03
    espejo_sabana.dibujar_sabana(lienzo, caida, tiempo * 10)

    sala_actrices.dibujar_coraline(lienzo, X_CORALINE, True)
    punta = (espejo_pasillo.ESPEJO.x - 10, Y_PISO - 70)
    pygame.draw.line(lienzo, espejo_sabana.TELA, (X_CORALINE + 12, Y_PISO - 40), punta, 3)
    detalles_ramas.lineas_movimiento(lienzo, X_CORALINE - 22, Y_PISO - 80, 50, False, (230, 226, 236))

    personajes.dibujar_gato(lienzo, X_GATO, Y_PISO + 4, True, tiempo)

    mostrar(ventana, lienzo)
