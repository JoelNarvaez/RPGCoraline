"""FONDO DEL FINAL CANONICO: LA MUSICA DE LOS RATONES."""

import math

import pygame

from interfaz.fondos.pintura import mostrar, brillo
from interfaz.fondos import casa_ramas
from interfaz.fondos import personajes
from interfaz.fondos import fin_partes

VENTANA = pygame.Rect(416, 46, 58, 76)
LUNA = (453, 66)
X_CORALINE = 462
Y_PISO = 300

CAPAS = {}


def crear_fijo() -> pygame.Surface:

    lienzo = casa_ramas.cuarto_noche(True).copy()
    personajes.dibujar_coraline_chica(lienzo, X_CORALINE, Y_PISO, False)
    return lienzo


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000
    lienzo = CAPAS["fijo"].copy()

    fin_partes.titilar(lienzo, tiempo, VENTANA, 9)
    brillo(lienzo, LUNA, 26 + int(math.sin(tiempo * 1.2) * 3), (230, 230, 255), 40)
    fin_partes.motas(lienzo, tiempo, pygame.Rect(424, 130, 90, 170), (250, 230, 170), 14, 6)

    # LAS NOTAS ENTRAN POR LA VENTANA Y BAJAN HASTA CORALINE
    fin_partes.notas_flotando(lienzo, tiempo, (VENTANA.right - 6, VENTANA.y + 10), (X_CORALINE + 10, Y_PISO - 96), 6, 0.1)

    mostrar(ventana, lienzo)
