"""FONDO DIBUJADO CON CODIGO: DONDE SE ACABA EL JARDIN DE LA OTRA CASA.

Es de noche. Junto al camino hay flores con ojitos que voltean a ver a
Coraline. Al fondo, el jardin se vuelve borroso, como un dibujo sin terminar:
primero se desenfoca, luego quedan solo rayas de lapiz y al final una niebla
lila. El gato espera sentado justo en la orilla. Se usa en cap04_r07.

mano_nada.py (cap04_r09) usa crear_escena() con Coraline en la orilla y le
hace un acercamiento.

Lo que se mueve: los ojitos de las flores siguen a Coraline, la niebla se
mece y el gato parpadea.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, mezclar, degradado, brillo, orillas_oscuras, mostrar
from interfaz.fondos import exterior_gato
from interfaz.fondos import personajes
from interfaz.fondos import detalles_ramas

Y_PISO = 300
X_CORALINE = 448
X_GATO = 556
INICIO_BORROSO = 500              # desde aqui el jardin se desenfoca
COLOR_NIEBLA = (150, 140, 170)

# FLORES EN PRIMER PLANO: (x, alto del tallo, color). PISAN MAS ABAJO QUE CORALINE
Y_FLORES = 352
FLORES = [(418, 60, (236, 120, 160)), (462, 74, (250, 210, 90)), (500, 56, (180, 140, 230)),
          (540, 68, (250, 250, 240)), (580, 52, (236, 120, 160)), (612, 64, (250, 210, 90))]

CAPAS = {}


# --------------------------------------------------
# PARTE FIJA
# --------------------------------------------------

def dibujar_jardin(lienzo: pygame.Surface) -> None:

    """CIELO DE LA OTRA CASA, SETOS OSCUROS Y PASTO CON UN CAMINITO DE PIEDRAS."""

    exterior_gato.dibujar_cielo(lienzo)

    # SETOS Y ARBUSTOS REDONDOS AL FONDO
    for i in range(9):
        x = i * 76 - 20
        pygame.draw.ellipse(lienzo, (40, 64, 58), (x, 214 - (i % 3) * 10, 96, 90))
        pygame.draw.ellipse(lienzo, (56, 86, 70), (x + 14, 222 - (i % 3) * 10, 50, 30))

    degradado(lienzo, pygame.Rect(0, Y_PISO - 20, ANCHO, ALTO - Y_PISO + 20), (70, 110, 76), (40, 66, 52), 5)

    for i in range(90):
        x = (i * 41) % ANCHO
        y = Y_PISO - 14 + (i * 17) % 70
        pygame.draw.line(lienzo, (96, 140, 92), (x, y), (x + 1, y - 3))

    # PIEDRAS DEL CAMINO QUE SE PIERDEN HACIA LA ORILLA
    for i in range(7):
        x = 330 + i * 46
        pygame.draw.ellipse(lienzo, (120, 110, 120), (x, Y_PISO + 8 + (i % 2) * 6, 30, 10))
        pygame.draw.ellipse(lienzo, (150, 140, 148), (x + 4, Y_PISO + 9 + (i % 2) * 6, 18, 4))


def dibujar_flor(lienzo: pygame.Surface, x: int, alto: int, color: tuple) -> None:

    """UNA FLOR GRANDE DE CINCO PETALOS CON CARITA (LOS OJITOS SE DIBUJAN APARTE)."""

    pygame.draw.line(lienzo, (50, 100, 56), (x, Y_FLORES), (x, Y_FLORES - alto), 3)
    pygame.draw.ellipse(lienzo, (70, 130, 70), (x - 12, Y_FLORES - alto // 2, 12, 6))
    pygame.draw.ellipse(lienzo, (70, 130, 70), (x + 1, Y_FLORES - alto // 3, 12, 6))

    cy = Y_FLORES - alto - 8

    for i in range(5):
        angulo = i / 5 * math.pi * 2 - math.pi / 2
        pygame.draw.circle(lienzo, color, (x + int(math.cos(angulo) * 10), cy + int(math.sin(angulo) * 10)), 9)

    pygame.draw.circle(lienzo, (250, 236, 200), (x, cy), 9)


def dibujar_dibujo_sin_terminar(lienzo: pygame.Surface, inicio: int = INICIO_BORROSO) -> None:

    """DESENFOCA LA PARTE DE ATRAS Y ENCIMA PONE NIEBLA Y RAYAS DE LAPIZ, COMO BORRADOR."""

    detalles_ramas.borroso(lienzo, pygame.Rect(inicio, 0, ANCHO - inicio, ALTO), 6)

    capa = pygame.Surface((ANCHO, ALTO), pygame.SRCALPHA)

    for x in range(inicio, ANCHO):
        avance = min((x - inicio) / 120, 1)
        pygame.draw.line(capa, (*COLOR_NIEBLA, int(235 * avance ** 1.3)), (x, 0), (x, ALTO))

    lienzo.blit(capa, (0, 0))

    # RAYAS DE LAPIZ: UN ARBUSTO Y UN ARBOL QUE NADIE TERMINO DE DIBUJAR
    lapiz = mezclar(COLOR_NIEBLA, (40, 36, 60), 0.45)
    pygame.draw.arc(lienzo, lapiz, (560, 150, 70, 60), 0.2, 2.9, 1)
    pygame.draw.line(lienzo, lapiz, (592, 206), (592, 296))
    pygame.draw.line(lienzo, lapiz, (598, 210), (598, 296))
    pygame.draw.arc(lienzo, lapiz, (600, 236, 40, 36), 0.4, 2.6, 1)

    for i in range(8):
        y = 200 + i * 13
        pygame.draw.line(lienzo, lapiz, (612 + (i * 5) % 14, y), (630 + (i * 7) % 10, y - 6))


def crear_escena(x_coraline: int, inicio: int = INICIO_BORROSO) -> pygame.Surface:

    """LA ESCENA SIN LO QUE SE MUEVE (EL GATO SE DIBUJA APARTE). inicio: DONDE EMPIEZA LO BORROSO."""

    lienzo = pygame.Surface((ANCHO, ALTO))

    dibujar_jardin(lienzo)

    dibujar_dibujo_sin_terminar(lienzo, inicio)

    brillo(lienzo, (x_coraline + 20, 250), 90, (200, 180, 230), 26)

    personajes.dibujar_coraline_chica(lienzo, x_coraline, Y_PISO, True)

    # LAS FLORES VAN ENFRENTE, MEDIO BORRADAS LAS QUE QUEDAN EN LA NIEBLA
    capa = pygame.Surface((ANCHO, ALTO), pygame.SRCALPHA)
    for x, alto, color in FLORES:
        dibujar_flor(capa, x, alto, color)
    lienzo.blit(capa, (0, 0))

    orillas_oscuras(lienzo)

    return lienzo


# --------------------------------------------------
# LO QUE SE MUEVE
# --------------------------------------------------

def dibujar_ojitos(lienzo: pygame.Surface, tiempo: float, x_coraline: int) -> None:

    """CADA FLOR TIENE DOS OJITOS QUE MIRAN HACIA CORALINE (Y PARPADEAN A DESTIEMPO)."""

    for i, (x, alto, color) in enumerate(FLORES):

        cy = Y_FLORES - alto - 8
        mira = -2 if x_coraline < x else 2          # la carita voltea hacia ella

        if (tiempo + i * 0.7) % 4 < 0.15:
            pygame.draw.line(lienzo, (40, 30, 40), (x - 4 + mira, cy), (x + 3 + mira, cy))
            continue

        for ojo in (-4, 1):
            pygame.draw.rect(lienzo, (255, 255, 255), (x + ojo + mira, cy - 2, 3, 4))
            pygame.draw.rect(lienzo, (30, 20, 30), (x + ojo + mira + (1 if mira > 0 else 0), cy - 1, 2, 3))

        pygame.draw.line(lienzo, (150, 80, 80), (x - 1 + mira, cy + 4), (x + 1 + mira, cy + 4))


def dibujar_niebla(lienzo: pygame.Surface, tiempo: float) -> None:

    """FRANJAS DE NIEBLA QUE VAN Y VIENEN SOBRE LA ORILLA DEL MUNDO."""

    capa = pygame.Surface((ANCHO, ALTO), pygame.SRCALPHA)

    for i in range(4):
        x = INICIO_BORROSO - 20 + int(math.sin(tiempo * 0.6 + i) * 18) + i * 30
        pygame.draw.ellipse(capa, (*COLOR_NIEBLA, 40), (x, 120 + i * 50, 120, 40))

    lienzo.blit(capa, (0, 0))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_escena(X_CORALINE)

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    dibujar_ojitos(lienzo, tiempo, X_CORALINE)
    dibujar_niebla(lienzo, tiempo)
    personajes.dibujar_gato(lienzo, X_GATO, Y_PISO + 2, False, tiempo)

    mostrar(ventana, lienzo)
