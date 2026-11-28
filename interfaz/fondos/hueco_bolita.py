"""FONDO DIBUJADO CON CODIGO: CORALINE HECHA BOLITA DETRAS DEL ESPEJO.

El hueco de hueco_espejo.py visto de cerca (al doble). Coraline sentada en el piso con las
rodillas contra el pecho y los ojos cerrados. De la pared sale una manita
palida, de nino, que busca la suya con mucho cuidado. Se usa en cap07_r01.

Lo que se mueve: la manita que se acerca despacio, le roza la mano y se
retira; Coraline tiembla un poquito cuando la toca, y el polvo del vidrio.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO
from interfaz.fondos.pintura import mostrar
from interfaz.fondos import hueco_espejo
from interfaz.fondos import detalles_ramas
from interfaz.fondos import partes_ramas

Y_PISO = hueco_espejo.Y_PISO
X_CORALINE = 482
MANO_CORALINE = (X_CORALINE + 16, Y_PISO - 17)     # el guante que abraza las rodillas
ACERCAMIENTO = (260, 135)                           # la escena se ve al doble desde aqui

CAPAS = {}


def crear_fijo() -> pygame.Surface:

    lienzo = pygame.Surface((ANCHO, ALTO))

    hueco_espejo.dibujar_hueco(lienzo, 0.8)
    hueco_espejo.luz_del_vidrio(lienzo)

    # SOLO LA ORILLA DE CORALINE RECIBE LA LUZ DEL VIDRIO: EL RESTO SE QUEDA EN SOMBRA
    capa = pygame.Surface((ANCHO, ALTO), pygame.SRCALPHA)
    partes_ramas.coraline_sentada(capa, X_CORALINE, Y_PISO, True)
    lienzo.blit(capa, (0, 0))
    detalles_ramas.luz(lienzo, (hueco_espejo.HUECO.x + 6, MANO_CORALINE[1]), 30, (150, 170, 220), 24)

    return lienzo


def avance_mano(tiempo: float) -> float:

    """0 = METIDA EN LA PARED, 1 = TOCANDO EL GUANTE. TARDA, SE QUEDA UN RATO Y SE VA (CICLO DE 7 s)."""

    fase = tiempo % 7

    if fase < 3:
        return (1 - math.cos(fase / 3 * math.pi)) / 2
    if fase < 4.5:
        return 1.0
    if fase < 6:
        return (1 + math.cos((fase - 4.5) / 1.5 * math.pi)) / 2

    return 0.0


def dibujar_manita(lienzo: pygame.Surface, tiempo: float) -> None:

    """LA MANITA PALIDA SALE DE LA PARED IZQUIERDA HACIA EL GUANTE DE CORALINE."""

    avance = avance_mano(tiempo)
    inicio = hueco_espejo.HUECO.x
    x = inicio + int(avance * (MANO_CORALINE[0] - 14 - inicio))
    y = MANO_CORALINE[1] + 2

    capa = pygame.Surface((ANCHO, ALTO), pygame.SRCALPHA)
    alfa = 90 + int(avance * 90)

    pygame.draw.line(capa, (*hueco_espejo.COLOR_FANTASMA_SOMBRA, alfa // 2), (inicio, y + 2), (x - 3, y + 1), 3)
    pygame.draw.ellipse(capa, (*hueco_espejo.COLOR_FANTASMA, alfa), (x - 5, y - 3, 8, 7))

    # DEDITOS QUE SE ESTIRAN MAS CUANDO YA LA VAN A TOCAR
    for i in range(4):
        largo = 4 + int(avance * 3) + (i % 2)
        pygame.draw.line(capa, (*hueco_espejo.COLOR_FANTASMA, alfa), (x + 2, y - 2 + i * 2), (x + 2 + largo, y - 3 + i * 2))

    if avance > 0.4:
        detalles_ramas.luz(capa, (x + 4, y), 14, (190, 206, 246), int(avance * 40))

    lienzo.blit(capa, (0, 0))


def dibujar_escalofrio(lienzo: pygame.Surface, tiempo: float) -> None:

    """CUANDO LA MANITA LA TOCA, TRES RAYITAS DE ESCALOFRIO A LOS LADOS DE CORALINE."""

    if avance_mano(tiempo) < 0.98:
        return

    temblor = int(tiempo * 12) % 2
    color = (170, 186, 230)

    for i in range(3):
        y = Y_PISO - 60 + i * 9
        pygame.draw.line(lienzo, color, (X_CORALINE + 30 + temblor, y), (X_CORALINE + 34 + temblor, y + 2))
        pygame.draw.line(lienzo, color, (X_CORALINE - 22 - temblor, y), (X_CORALINE - 26 - temblor, y + 2))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    hueco_espejo.dibujar_polvo(lienzo, tiempo)
    dibujar_manita(lienzo, tiempo)
    dibujar_escalofrio(lienzo, tiempo)

    mostrar(ventana, partes_ramas.acercar(lienzo, ACERCAMIENTO[0], ACERCAMIENTO[1]))
