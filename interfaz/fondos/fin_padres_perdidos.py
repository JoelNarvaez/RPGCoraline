"""FONDO DEL FINAL MALO: UNA FAMILIA DE UNA SOLA PERSONA."""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, mostrar, brillo, orillas_oscuras
from interfaz.fondos import espejo_pasillo
from interfaz.fondos import espejo_padres
from interfaz.fondos import personajes
from interfaz.fondos import fin_partes

VIDRIO = espejo_pasillo.VIDRIO
Y_PISO = espejo_pasillo.Y_PISO
X_CORALINE = VIDRIO.x - 110

CAPAS = {}


def crear_fijo() -> pygame.Surface:

    lienzo = pygame.Surface((ANCHO, ALTO))
    espejo_pasillo.dibujar_pasillo(lienzo)
    espejo_pasillo.dibujar_marco(lienzo)
    espejo_pasillo.dibujar_vidrio(lienzo)
    niebla = pygame.Surface(VIDRIO.size, pygame.SRCALPHA)
    niebla.fill((24, 30, 48, 160))
    lienzo.blit(niebla, VIDRIO.topleft)
    personajes.dibujar_coraline_chica(lienzo, X_CORALINE, Y_PISO, False)
    fin_partes.velo(lienzo, (10, 16, 40, 80))
    brillo(lienzo, VIDRIO.center, 90, (170, 190, 230), 30)
    orillas_oscuras(lienzo)
    return lienzo


def dibujar_golpes(lienzo: pygame.Surface, tiempo: float) -> None:

    """ONDAS EN EL VIDRIO DONDE GOLPEAN (SIN RUIDO)."""

    for k in range(2):
        fase = (tiempo * 0.7 + k * 0.5) % 1
        centro = (VIDRIO.x + 26 + k * 46, VIDRIO.y + 70 + k * 8)
        radio = 2 + int(fase * 14)
        capa = pygame.Surface((ANCHO, ALTO), pygame.SRCALPHA)
        pygame.draw.circle(capa, (200, 214, 240, int(160 * (1 - fase))), centro, radio, 1)
        lienzo.blit(capa, (0, 0))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()
        CAPAS["fantasmas"] = espejo_padres.crear_fantasmas()

    tiempo = pygame.time.get_ticks() / 1000
    lienzo = CAPAS["fijo"].copy()

    fantasmas = CAPAS["fantasmas"].copy()
    fantasmas.set_alpha(int(40 + 110 * (math.sin(tiempo * 0.8) + 1) / 2))
    lienzo.blit(fantasmas, VIDRIO.topleft)
    dibujar_golpes(lienzo, tiempo)
    fin_partes.motas(lienzo, tiempo, pygame.Rect(VIDRIO.x - 160, 120, 300, 180), (180, 190, 210), 12, 3)
    mostrar(ventana, lienzo)
