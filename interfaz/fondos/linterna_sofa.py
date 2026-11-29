"""FONDO DIBUJADO CON CODIGO: DEBAJO DEL SOFA SOLO HAY POLVO Y UN CALCETIN PERDIDO.

El salon de noche (algo_bajo_muebles.py). El papa, en cuatro patas, alumbra debajo del sofa con una
linterna: el rayo de luz deja ver bolitas de polvo y un calcetin perdido,
nada mas. "Seguro es un raton". Coraline, de brazos atras, sabe que no: en
su nube, un raton tachado. Se usa en cap12_r04.

Lo que se mueve: el rayo de la linterna que barre debajo del sofa, las
bolitas de polvo que ruedan, la nube de Coraline y la luz de la lampara.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, mostrar
from interfaz.fondos import personajes
from interfaz.fondos import algo_bajo_muebles
from interfaz.fondos import casa_ramas
from interfaz.fondos import detalles_ramas
from interfaz.fondos import partes_ramas

Y_PISO = algo_bajo_muebles.Y_PISO
SOFA_DX = 0
HUECO = algo_bajo_muebles.HUECO.move(SOFA_DX, 0)
X_PAPA = 512
X_CORALINE = 612
NUBE = pygame.Rect(560, 120, 60, 42)

CAPAS = {}


def crear_fijo() -> pygame.Surface:

    lienzo = casa_ramas.salon_noche(SOFA_DX)
    CAPAS["mano"] = casa_ramas.dibujar_papa_agachado(lienzo, X_PAPA, Y_PISO, False)
    personajes.dibujar_coraline_chica(lienzo, X_CORALINE, Y_PISO, False)
    return lienzo


def dibujar_rayo(lienzo: pygame.Surface, tiempo: float) -> None:

    """EL RAYO DE LA LINTERNA QUE BARRE DE UN LADO A OTRO DEBAJO DEL SOFA."""

    mano = CAPAS["mano"]
    pygame.draw.rect(lienzo, (60, 60, 70), (mano[0] - 4, mano[1] - 3, 10, 5))
    barre = int(math.sin(tiempo * 1.2) * 40)
    centro = (HUECO.centerx + barre, HUECO.centery)
    capa = pygame.Surface((ANCHO, ALTO), pygame.SRCALPHA)
    pygame.draw.polygon(capa, (255, 240, 180, 70), [(mano[0] - 4, mano[1] - 2), (mano[0] - 4, mano[1] + 2),
                                                    (centro[0] - 30, HUECO.bottom), (centro[0] + 10, HUECO.y)])
    lienzo.blit(capa, (0, 0))
    detalles_ramas.luz(lienzo, centro, 26, (255, 240, 180), 70)

    # LO QUE HAY: BOLITAS DE POLVO Y EL CALCETIN
    for k in range(4):
        x = HUECO.x + 20 + k * 26 + int(math.sin(tiempo + k) * 2)
        if abs(x - centro[0]) < 40:
            pygame.draw.circle(lienzo, (150, 146, 140), (x, HUECO.bottom - 3), 3)
            lienzo.set_at((x - 2, HUECO.bottom - 5), (190, 186, 180))
    if abs(HUECO.x + 70 - centro[0]) < 46:
        pygame.draw.polygon(lienzo, (200, 90, 110), [(HUECO.x + 62, HUECO.bottom - 2), (HUECO.x + 78, HUECO.bottom - 2),
                                                     (HUECO.x + 78, HUECO.bottom - 7), (HUECO.x + 68, HUECO.bottom - 7)])
        pygame.draw.line(lienzo, (240, 236, 230), (HUECO.x + 74, HUECO.bottom - 7), (HUECO.x + 78, HUECO.bottom - 7))


def dibujar_nube(lienzo: pygame.Surface) -> None:

    """UN RATONCITO GRIS TACHADO: NO ES UN RATON."""

    detalles_ramas.nube(lienzo, NUBE, (X_CORALINE, Y_PISO - 92))
    x, y = NUBE.center
    pygame.draw.ellipse(lienzo, (150, 150, 160), (x - 10, y - 4, 18, 10))
    pygame.draw.circle(lienzo, (150, 150, 160), (x + 8, y - 2), 4)
    pygame.draw.circle(lienzo, (190, 150, 160), (x + 6, y - 6), 2)
    pygame.draw.line(lienzo, (150, 150, 160), (x - 10, y + 2), (x - 16, y - 2))
    rojo = (210, 40, 50)
    pygame.draw.line(lienzo, rojo, (x - 16, y - 12), (x + 16, y + 10), 3)
    pygame.draw.line(lienzo, rojo, (x - 16, y + 10), (x + 16, y - 12), 3)


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000
    lienzo = CAPAS["fijo"].copy()

    dibujar_rayo(lienzo, tiempo)
    dibujar_nube(lienzo)

    partes_ramas.orillas(lienzo)
    mostrar(ventana, lienzo)
