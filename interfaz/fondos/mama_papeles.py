"""FONDO DIBUJADO CON CODIGO: LA MAMA RODEADA DE PAPELES.

El cuarto donde trabaja la mama, en la misma tarde de lluvia del reto de
las puertas (estudio_lluvioso.py). Ella esta parada frente a su escritorio
lleno de montones de papeles, con la lampara prendida, y no voltea. Coraline
la mira desde atras. Hay hojas tiradas en el piso. Se usa en cap01_r16 y
cap01_r18.

Lo que se mueve: la lluvia en la ventana, una hoja que se mueve con el aire
y la luz de la lampara que parpadea un poquito.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO
from interfaz.fondos.pintura import capa_vacia, pegar_con_contorno, mezclar, degradado, brillo, orillas_oscuras, mostrar
from interfaz.fondos.pintura import tablas_de_madera
from interfaz.fondos import personajes

Y_PISO = 296
VENTANA = pygame.Rect(540, 54, 66, 86)
ESCRITORIO = pygame.Rect(530, 214, 104, 10)      # la tabla de arriba
LAMPARA = (618, 176)
X_MAMA = 504
X_CORALINE = 440

COLOR_PARED = (96, 88, 112)

CAPAS = {}


def dibujar_cuarto(lienzo: pygame.Surface) -> None:

    """PARED LILA GRISACEA CON ZOCLO, PISO DE MADERA, LA VENTANA (LA LLUVIA VA APARTE) Y UN CORCHO."""

    degradado(lienzo, pygame.Rect(0, 0, ANCHO, Y_PISO), mezclar(COLOR_PARED, (0, 0, 0), 0.55), COLOR_PARED, 20)

    pygame.draw.rect(lienzo, mezclar(COLOR_PARED, (0, 0, 0), 0.4), (0, Y_PISO - 8, ANCHO, 8))

    tablas_de_madera(lienzo, pygame.Rect(0, Y_PISO, ANCHO, ALTO - Y_PISO), (88, 62, 50), 9)

    pygame.draw.rect(lienzo, (60, 50, 60), VENTANA.inflate(8, 8))
    degradado(lienzo, VENTANA, (70, 78, 104), (110, 118, 140), 5)
    pygame.draw.line(lienzo, (60, 50, 60), VENTANA.midtop, VENTANA.midbottom, 2)
    pygame.draw.line(lienzo, (60, 50, 60), VENTANA.midleft, VENTANA.midright, 2)

    # TABLERO DE CORCHO CON NOTAS PEGADAS
    pygame.draw.rect(lienzo, (150, 110, 70), (448, 80, 60, 44))
    pygame.draw.rect(lienzo, (90, 62, 44), (448, 80, 60, 44), 2)
    for x, y, color in [(454, 86, (236, 220, 130)), (476, 90, (230, 230, 230)), (490, 102, (200, 230, 200)),
                        (458, 104, (240, 190, 190))]:
        pygame.draw.rect(lienzo, color, (x, y, 12, 12))
        pygame.draw.circle(lienzo, (200, 50, 50), (x + 6, y + 1), 1)


def dibujar_escritorio(lienzo: pygame.Surface) -> None:

    """ESCRITORIO CON MONTONES DE PAPELES, UNA TAZA, LA LAMPARA Y HOJAS EN EL PISO."""

    capa = capa_vacia()
    madera = (110, 74, 52)

    pygame.draw.rect(capa, madera, ESCRITORIO)
    pygame.draw.rect(capa, mezclar(madera, (0, 0, 0), 0.25), (ESCRITORIO.x + 4, ESCRITORIO.bottom, 40, 34))
    pygame.draw.rect(capa, mezclar(madera, (0, 0, 0), 0.25), (ESCRITORIO.right - 10, ESCRITORIO.bottom, 6,
                                                                Y_PISO - ESCRITORIO.bottom))
    pygame.draw.rect(capa, mezclar(madera, (0, 0, 0), 0.25), (ESCRITORIO.x + 4, ESCRITORIO.bottom + 34, 6,
                                                                Y_PISO - ESCRITORIO.bottom - 34))

    for k in range(2):
        pygame.draw.line(capa, (200, 170, 110), (ESCRITORIO.x + 18, ESCRITORIO.bottom + 10 + k * 14),
                         (ESCRITORIO.x + 28, ESCRITORIO.bottom + 10 + k * 14), 2)

    # MONTONES DE PAPELES DE DISTINTAS ALTURAS
    for x, alto in [(ESCRITORIO.x + 6, 22), (ESCRITORIO.x + 30, 12), (ESCRITORIO.x + 52, 30)]:
        for k in range(alto // 3):
            chueco = (k * 5) % 3 - 1
            pygame.draw.rect(capa, (236, 232, 220) if k % 2 else (216, 212, 200),
                             (x + chueco, ESCRITORIO.y - 3 - k * 3, 20, 3))

    # LAMPARA DE BRAZO
    pygame.draw.line(capa, (40, 40, 48), (LAMPARA[0] + 4, ESCRITORIO.y), (LAMPARA[0] + 8, LAMPARA[1] + 14), 3)
    pygame.draw.line(capa, (40, 40, 48), (LAMPARA[0] + 8, LAMPARA[1] + 14), (LAMPARA[0], LAMPARA[1]), 3)
    pygame.draw.polygon(capa, (60, 110, 80), [(LAMPARA[0] - 12, LAMPARA[1] + 8), (LAMPARA[0] + 2, LAMPARA[1] - 4),
                                              (LAMPARA[0] + 6, LAMPARA[1] + 4), (LAMPARA[0] - 4, LAMPARA[1] + 14)])

    pegar_con_contorno(lienzo, capa)

    # HOJAS TIRADAS EN EL PISO
    for x, y in [(560, Y_PISO + 14), (596, Y_PISO + 28), (472, Y_PISO + 22)]:
        pygame.draw.polygon(lienzo, (226, 222, 210), [(x, y), (x + 14, y - 3), (x + 17, y + 6), (x + 3, y + 9)])
        pygame.draw.line(lienzo, (160, 160, 170), (x + 4, y + 2), (x + 12, y))


def crear_fijo() -> pygame.Surface:

    lienzo = pygame.Surface((ANCHO, ALTO))

    dibujar_cuarto(lienzo)
    dibujar_escritorio(lienzo)

    personajes.dibujar_mama(lienzo, X_MAMA, Y_PISO + 6, True, 1)
    personajes.dibujar_coraline_chica(lienzo, X_CORALINE, Y_PISO + 8, True)

    brillo(lienzo, (LAMPARA[0] - 8, ESCRITORIO.y - 6), 70, (255, 200, 120), 90)
    orillas_oscuras(lienzo)

    return lienzo


# --------------------------------------------------
# LO QUE SE MUEVE
# --------------------------------------------------

def dibujar_lluvia(lienzo: pygame.Surface, tiempo: float) -> None:

    """GOTAS QUE CAEN EN EL VIDRIO DE LA VENTANA."""

    for i in range(24):

        x = VENTANA.x + 2 + (i * 23) % (VENTANA.width - 4)
        y = VENTANA.y + int((tiempo * 140 + i * 31) % VENTANA.height)

        pygame.draw.line(lienzo, (150, 166, 206), (x, y), (x - 1, min(y + 4, VENTANA.bottom - 1)))


def dibujar_hoja(lienzo: pygame.Surface, tiempo: float) -> None:

    """LA HOJA DE HASTA ARRIBA DEL MONTON MAS ALTO SE LEVANTA CON EL AIRE."""

    alza = int(max(0.0, math.sin(tiempo * 1.5)) * 3)
    x = ESCRITORIO.x + 52
    y = ESCRITORIO.y - 33

    pygame.draw.polygon(lienzo, (246, 242, 232), [(x, y + 2), (x + 20, y + 2), (x + 22, y - alza), (x + 4, y - alza)])


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    dibujar_lluvia(lienzo, tiempo)
    dibujar_hoja(lienzo, tiempo)

    # LA LAMPARA BAJA UN POQUITO DE LUZ DE VEZ EN CUANDO
    if tiempo % 5 < 0.1:
        sombra = pygame.Surface((ANCHO, ALTO))
        sombra.set_alpha(30)
        lienzo.blit(sombra, (0, 0))

    mostrar(ventana, lienzo)
