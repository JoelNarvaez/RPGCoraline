"""FONDO DEL FINAL AGRIDULCE: SIN DESPEDIDA."""

import pygame

from interfaz.fondos.pintura import mostrar, brillo
from interfaz.fondos import casa_ramas
from interfaz.fondos import personajes
from interfaz.fondos import partes_ramas
from interfaz.fondos import fin_partes

Y_PISO = 300
X_CORALINE = 392
LUZ = (640, 230)
NINOS = [("capa", 0), ("cofia", 26), ("pequeno", 50)]
CICLO = 12

CAPAS = {}


def crear_fijo() -> pygame.Surface:

    lienzo = casa_ramas.prado(True).copy()
    fin_partes.velo(lienzo, (70, 40, 90, 50))
    brillo(lienzo, LUZ, 150, (255, 240, 210), 90)
    personajes.dibujar_coraline_chica(lienzo, X_CORALINE, Y_PISO, True)
    return lienzo


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000
    fase = (tiempo % CICLO) / CICLO
    lienzo = CAPAS["fijo"].copy()

    # LOS NINOS SE ALEJAN HACIA LA LUZ Y SE VAN BORRANDO, SIN VOLTEAR
    for quien, atras in NINOS:
        x = 450 + atras + int(fase * 150)
        alfa = int(255 * max(0.0, 1 - fase * 1.15))
        if alfa > 0:
            casa_ramas.nino(lienzo, quien, x, 196 - atras // 6, tiempo, alfa)

    if 0.2 < fase < 0.7:
        partes_ramas.globo_con_letras(lienzo, (X_CORALINE + 6, Y_PISO - 120), "ESPEREN", (X_CORALINE + 4, Y_PISO - 98), False)

    fin_partes.motas(lienzo, tiempo, pygame.Rect(440, 120, 200, 180), (255, 236, 200), 18, 8)
    mostrar(ventana, lienzo)
