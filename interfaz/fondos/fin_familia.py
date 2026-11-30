"""FONDO DEL FINAL DE LA FAMILIA: LOS TRES EN EL JARDIN."""

import math

import pygame

from interfaz.fondos.pintura import mostrar, brillo
from interfaz.fondos import casa_ramas
from interfaz.fondos import personajes
from interfaz.fondos import fin_partes

Y_PISO = 296
X_PAPA = 452
X_CORALINE = 512
X_MAMA = 572
GUANTES = [(538, 304), (546, 306)]

CAPAS = {}


def dibujar_picnic(lienzo: pygame.Surface) -> None:

    """SANDWICHES EN EL MANTEL Y LOS GUANTES VERDES FOSFORESCENTES."""

    for x, y in [(488, 306), (600, 304)]:
        pygame.draw.polygon(lienzo, (240, 220, 170), [(x, y), (x + 9, y), (x + 4, y - 6)])
        pygame.draw.line(lienzo, (120, 190, 90), (x + 1, y - 1), (x + 8, y - 1))
    for x, y in GUANTES:
        pygame.draw.rect(lienzo, (120, 255, 90), (x, y - 4, 6, 6))
        pygame.draw.rect(lienzo, (90, 220, 60), (x, y + 1, 6, 1))


def crear_fijo() -> pygame.Surface:

    lienzo = casa_ramas.prado().copy()
    dibujar_picnic(lienzo)
    casa_ramas.dibujar_papa(lienzo, X_PAPA, Y_PISO, True)
    personajes.dibujar_coraline_chica(lienzo, X_CORALINE, Y_PISO + 2, False)
    personajes.dibujar_mama(lienzo, X_MAMA, Y_PISO, False, 1)
    return lienzo


def dibujar_mariposa(lienzo: pygame.Surface, tiempo: float, k: int) -> None:

    """UNA MARIPOSA QUE DA VUELTAS SOBRE EL PRADO ALETEANDO."""

    x = 400 + int(math.sin(tiempo * 0.5 + k * 3) * 90) + k * 60
    y = 200 + int(math.sin(tiempo * 0.9 + k) * 30)
    abre = abs(math.sin(tiempo * 10 + k))
    color = [(250, 200, 80), (200, 160, 250)][k]
    ala = 1 + int(abre * 3)
    pygame.draw.ellipse(lienzo, color, (x - ala - 1, y - 2, ala, 4))
    pygame.draw.ellipse(lienzo, color, (x + 1, y - 2, ala, 4))
    lienzo.set_at((x, y), (40, 30, 30))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000
    lienzo = CAPAS["fijo"].copy()

    for x, y in GUANTES:
        if math.sin(tiempo * 3) > 0.6:
            brillo(lienzo, (x + 3, y - 1), 6, (160, 255, 120), 60)
    fin_partes.corazones(lienzo, tiempo, X_CORALINE, Y_PISO - 100, (240, 110, 140), 3)
    fin_partes.corazones(lienzo, tiempo + 1.1, X_MAMA - 6, Y_PISO - 128, (250, 150, 170), 2)
    fin_partes.corazones(lienzo, tiempo + 2.2, X_PAPA + 4, Y_PISO - 168, (250, 150, 170), 2)
    dibujar_mariposa(lienzo, tiempo, 0)
    dibujar_mariposa(lienzo, tiempo, 1)
    fin_partes.motas(lienzo, tiempo, pygame.Rect(360, 120, 280, 160), (255, 250, 210), 16, 3)
    mostrar(ventana, lienzo)
