"""FONDO DIBUJADO CON CODIGO: "QUE SUENO TAN RARO". LOS PAPAS SE RIEN CON CARINO.

El salon de tarde con el sillon de la abuela (despertar_sillon.py). Coraline,
ya despierta y sentada, les cuenta todo: en su nube se ven la puerta
pequena, un boton y el espejo. Sus papas estan parados frente a ella, se
miran y se rien con carino ("JA"). El papa piensa en la pizza congelada:
en su globo, una rebanada con humito. Se usa en cap12_r01.

Lo que se mueve: los "JA" de los papas, la nube de Coraline que cambia de
dibujo, el humito de la pizza y las motitas del rayo de sol.
"""

import math

import pygame

from interfaz.fondos.pintura import mostrar
from interfaz.fondos import personajes
from interfaz.fondos import despertar_sillon
from interfaz.fondos import casa_ramas
from interfaz.fondos import detalles_ramas

Y_PISO = despertar_sillon.Y_PISO
X_MAMA = 504
X_PAPA = 566
NUBE = pygame.Rect(400, 92, 64, 46)
GLOBO = pygame.Rect(580, 64, 48, 36)


def dibujar_nube(lienzo: pygame.Surface, tiempo: float) -> None:

    """LO QUE CUENTA CORALINE, UNA COSA A LA VEZ: LA PUERTA, UN BOTON, EL ESPEJO."""

    detalles_ramas.nube(lienzo, NUBE, (despertar_sillon.X_CORALINE, despertar_sillon.Y_ASIENTO - 60))
    cual = int(tiempo / 1.5) % 3
    x, y = NUBE.center
    if cual == 0:
        pygame.draw.rect(lienzo, (110, 76, 60), (x - 7, y - 10, 14, 20), border_top_left_radius=6, border_top_right_radius=6)
        pygame.draw.circle(lienzo, (200, 170, 90), (x + 4, y + 1), 1)
    elif cual == 1:
        pygame.draw.circle(lienzo, (30, 26, 30), (x, y), 8)
        for dx, dy in [(-2, -2), (2, -2), (-2, 2), (2, 2)]:
            lienzo.set_at((x + dx, y + dy), (150, 140, 140))
        pygame.draw.line(lienzo, (150, 140, 140), (x - 3, y - 3), (x + 3, y + 3))
    else:
        pygame.draw.ellipse(lienzo, (170, 130, 70), (x - 9, y - 12, 18, 24))
        pygame.draw.ellipse(lienzo, (190, 210, 226), (x - 6, y - 9, 12, 18))


def dibujar_pizza(lienzo: pygame.Surface, tiempo: float) -> None:

    """EL GLOBO DEL PAPA: UNA REBANADA DE PIZZA CONGELADA CON UN HUMITO VERDOSO."""

    detalles_ramas.nube(lienzo, GLOBO, casa_ramas.cabeza_papa(X_PAPA, Y_PISO))
    x, y = GLOBO.centerx, GLOBO.centery + 6
    pygame.draw.polygon(lienzo, (230, 180, 90), [(x - 10, y - 10), (x + 10, y - 10), (x, y + 6)])
    pygame.draw.line(lienzo, (190, 130, 60), (x - 10, y - 10), (x + 10, y - 10), 2)
    for dx, dy in [(-4, -6), (3, -5), (0, -1)]:
        pygame.draw.circle(lienzo, (200, 60, 60), (x + dx, y + dy), 1)
    for k in range(2):
        sube = (tiempo * 0.8 + k * 0.5) % 1
        pygame.draw.line(lienzo, (160, 190, 150), (x - 3 + k * 6, y - 13 - int(sube * 6)), (x - 2 + k * 6, y - 16 - int(sube * 6)))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    capas = casa_ramas.salon_tarde()
    tiempo = pygame.time.get_ticks() / 1000

    lienzo = capas["atras"].copy()
    casa_ramas.coraline_en_sillon(lienzo, False)
    lienzo.blit(capas["frente"], (0, 0))

    personajes.dibujar_mama(lienzo, X_MAMA, Y_PISO, False, 1)
    casa_ramas.dibujar_papa(lienzo, X_PAPA, Y_PISO, False)
    lienzo.blit(capas["rayo"], (0, 0))
    despertar_sillon.dibujar_polvo(lienzo, tiempo)

    casa_ramas.golpe_risa(lienzo, X_MAMA - 20, Y_PISO - 160, tiempo)
    casa_ramas.golpe_risa(lienzo, X_PAPA - 18, Y_PISO - 168, tiempo, 0.4)
    dibujar_nube(lienzo, tiempo)
    dibujar_pizza(lienzo, tiempo)

    lienzo.blit(capas["orillas"], (0, 0))
    mostrar(ventana, lienzo)
