"""FONDO DIBUJADO CON CODIGO: LA SEÑORITA FORCIBLE VOLTEA LA TAZA BOCA ABAJO.

La sala de las vecinas (sala_actrices.py) con la luz baja. La señorita
Forcible, palida, ya volteo la taza boca abajo sobre su platito y le da
palmaditas en la mano a Coraline sin decir nada. En un circulo de
acercamiento se ve la taza volteada, con las hojas de te regadas. Coraline
tiene el estomago revuelto (una espiral en la panza). Se usa en cap05_r13.

Lo que se mueve: las palmaditas, la espiral del estomago y un brillo oscuro
que late alrededor de la taza.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, capa_vacia, pegar_con_contorno, brillo, orillas_oscuras, mostrar
from interfaz.fondos import sala_actrices
from interfaz.fondos import personajes
from interfaz.fondos import detalles_ramas

Y_PISO = sala_actrices.Y_PISO
X_CORALINE = 456
X_MESA = 508
X_FORCIBLE = 560
X_SPINK = 618
TAZA = (X_MESA + 10, 242)
LUPA = (560, 74, 46)                  # centro y radio del circulo de acercamiento

CAPAS = {}


def dibujar_taza_volteada(lienzo: pygame.Surface, x: int, y: int, u: int) -> None:

    """PLATITO Y TAZA BOCA ABAJO, CON HOJITAS DE TE REGADAS. u ES EL TAMAÑO DE CADA PIXEL."""

    pygame.draw.ellipse(lienzo, (210, 206, 200), (x - 10 * u, y - 1 * u, 20 * u, 5 * u))
    pygame.draw.ellipse(lienzo, sala_actrices.COLOR_PORCELANA, (x - 9 * u, y - 2 * u, 18 * u, 4 * u))
    pygame.draw.rect(lienzo, sala_actrices.COLOR_PORCELANA, (x - 5 * u, y - 8 * u, 10 * u, 7 * u),
                     border_top_left_radius=3 * u, border_top_right_radius=3 * u)
    pygame.draw.line(lienzo, (90, 120, 170), (x - 5 * u, y - 4 * u), (x + 4 * u, y - 4 * u), u)

    for dx, dy in [(-8, 1), (-6, 2), (7, 1), (8, 2), (5, 3)]:
        pygame.draw.rect(lienzo, (70, 56, 40), (x + dx * u, y + dy * u, u, u))


def crear_fijo() -> pygame.Surface:

    lienzo = pygame.Surface((ANCHO, ALTO))
    sala_actrices.dibujar_sala(lienzo)

    capa = capa_vacia()
    personajes.dibujar_spink(capa, X_SPINK, "normal")
    pegar_con_contorno(lienzo, capa)

    capa = capa_vacia()
    personajes.dibujar_forcible(capa, X_FORCIBLE, "normal", True)
    pegar_con_contorno(lienzo, capa)

    capa = capa_vacia()
    sala_actrices.dibujar_mesa(capa, X_MESA, False)
    dibujar_taza_volteada(capa, TAZA[0], TAZA[1], 1)
    pegar_con_contorno(lienzo, capa)

    sala_actrices.dibujar_coraline(lienzo, X_CORALINE, True)

    detalles_ramas.oscurecer(lienzo, (14, 10, 30, 100))
    brillo(lienzo, sala_actrices.LAMPARA, 70, sala_actrices.COLOR_LUZ_CALIDA, 30)

    # EL CIRCULO DE ACERCAMIENTO CON LA TAZA GRANDE
    x, y, r = LUPA
    pygame.draw.line(lienzo, (230, 220, 200), (x - r // 2, y + r - 6), TAZA, 1)
    pygame.draw.circle(lienzo, detalles_ramas.COLOR_CONTORNO, (x, y), r + 3)
    pygame.draw.circle(lienzo, (230, 220, 200), (x, y), r + 1)
    pygame.draw.circle(lienzo, (130, 60, 70), (x, y), r - 1)
    pygame.draw.circle(lienzo, (150, 76, 84), (x, y), r - 10)
    dibujar_taza_volteada(lienzo, x, y + 16, 4)

    orillas_oscuras(lienzo)

    return lienzo


def dibujar_palmaditas(lienzo: pygame.Surface, tiempo: float) -> None:

    """LA MANO DE FORCIBLE BAJA Y SUBE SOBRE LA MANO DE CORALINE."""

    golpe = int(abs(math.sin(tiempo * 4)) * 4)
    mano_coraline = (X_CORALINE + 14, Y_PISO - 34)
    mano = (mano_coraline[0] + 4, mano_coraline[1] - 3 - golpe)

    pygame.draw.line(lienzo, personajes.FORCIBLE_VESTIDO, (X_FORCIBLE - 16, Y_PISO - 92), mano, 5)
    pygame.draw.circle(lienzo, detalles_ramas.COLOR_CONTORNO, mano, 4)
    pygame.draw.circle(lienzo, personajes.FORCIBLE_PIEL_PALIDA, mano, 3)


def dibujar_espiral(lienzo: pygame.Surface, tiempo: float) -> None:

    """UNA ESPIRAL QUE GIRA EN LA PANZA DE CORALINE: ESTOMAGO REVUELTO."""

    cx, cy = X_CORALINE, Y_PISO - 38
    puntos = []

    for i in range(18):
        angulo = tiempo * 4 + i * 0.6
        radio = i * 0.4
        puntos.append((cx + int(math.cos(angulo) * radio), cy + int(math.sin(angulo) * radio)))

    pygame.draw.lines(lienzo, (150, 200, 110), False, puntos, 1)


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    personajes.dibujar_ojos_spink(lienzo, X_SPINK, tiempo, False)
    personajes.dibujar_ojos_forcible(lienzo, X_FORCIBLE, tiempo, "normal", True)
    dibujar_palmaditas(lienzo, tiempo)
    dibujar_espiral(lienzo, tiempo)

    fuerza = int(30 + math.sin(tiempo * 2) * 20)
    detalles_ramas.luz(lienzo, (LUPA[0], LUPA[1] + 10), 40, (60, 20, 60), fuerza)

    mostrar(ventana, lienzo)
