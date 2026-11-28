"""FONDO DIBUJADO CON CODIGO: CAMBIANDO DE CANAL HASTA QUE SE CANSA EL DEDO.

La sala de la tele (tele_ramas.py), Coraline sola con el control. La tele
cambia de canal sin parar (la de sala_tele.py) y en la pared un reloj gira
rapidisimo: pasa una hora y su mama no regresa. En la nube de Coraline, la
llave negra: no se le quita de la cabeza. Se usa en cap03_r02.

Lo que se mueve: los canales con su luz, las manecillas que vuelan, el dedo
que aprieta el boton ("CLIC") y la llave que brilla en la nube.
"""

import math

import pygame

from interfaz.fondos.pintura import capa_vacia, pegar_con_contorno, mostrar
from interfaz.fondos import sala_tele
from interfaz.fondos import detalles_ramas
from interfaz.fondos import tele_ramas

Y_PISO = tele_ramas.Y_PISO
X_CORALINE = sala_tele.X_CORALINE
RELOJ = (586, 120)
NUBE = pygame.Rect(470, 96, 54, 38)

CAPAS = {}


def crear_fijo() -> pygame.Surface:

    lienzo = tele_ramas.crear_sala(False, X_CORALINE)
    pygame.draw.rect(lienzo, (30, 30, 36), (X_CORALINE + 12, Y_PISO - 46, 4, 8))
    lienzo.set_at((X_CORALINE + 13, Y_PISO - 45), (220, 60, 60))

    return lienzo


def dibujar_llave(lienzo: pygame.Surface, tiempo: float) -> None:

    detalles_ramas.nube(lienzo, NUBE, (X_CORALINE + 2, Y_PISO - 84))
    x, y = NUBE.centerx, NUBE.centery
    capa = capa_vacia()
    pygame.draw.circle(capa, (40, 36, 44), (x - 8, y), 4, 2)
    pygame.draw.line(capa, (40, 36, 44), (x - 4, y), (x + 10, y), 2)
    pygame.draw.line(capa, (40, 36, 44), (x + 8, y), (x + 8, y + 4), 2)
    pygame.draw.line(capa, (40, 36, 44), (x + 4, y), (x + 4, y + 3), 2)
    pegar_con_contorno(lienzo, capa)

    if math.sin(tiempo * 3) > 0.6:
        lienzo.set_at((x - 9, y - 3), (255, 255, 255))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    sala_tele.dibujar_pantalla(lienzo, tiempo * 1.5)
    tele_ramas.manecillas(lienzo, RELOJ, 10, tiempo, 8)
    dibujar_llave(lienzo, tiempo)

    if (tiempo * 1.5) % 1.5 < 0.25:
        detalles_ramas.letras(lienzo, "CLIC", X_CORALINE + 18, Y_PISO - 60, (250, 240, 220))

    mostrar(ventana, lienzo)
