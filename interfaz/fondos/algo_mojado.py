"""FONDO DIBUJADO CON CODIGO: EN LA OSCURIDAD, ALGO MOJADO SE ARRASTRA.

El teatro abandonado (teatro_partes.py) casi a oscuras: Coraline apago la
linterna. La criatura deja de taparse los ojos y se arrastra hacia ella muy
despacio por el escenario, dejando un rastro que brilla de baba. Solo se
alcanzan a ver su silueta palida, los ojos de los perros y a Coraline, con la
gotita de nervios y la linterna apagada en la mano. Se usa en cap08_r14.

Lo que se mueve: la criatura avanza y se regresa (ciclo de 9 s), el rastro
brillante crece detras de ella, el "chap" del arrastre (ondas) y los ojos de
los perros.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, mostrar
from interfaz.fondos import personajes
from interfaz.fondos import teatro_abandonado
from interfaz.fondos import detalles_ramas
from interfaz.fondos import partes_ramas
from interfaz.fondos import teatro_partes

X_CORALINE = teatro_abandonado.X_CORALINE
Y_CORALINE = teatro_abandonado.Y_CORALINE
CICLO = 9.0

CAPAS = {}


def crear_fijo() -> pygame.Surface:

    lienzo = teatro_partes.crear_base(False)
    personajes.dibujar_coraline_chica(lienzo, X_CORALINE, Y_CORALINE, True)
    teatro_partes.dibujar_linterna(lienzo, X_CORALINE + 14, Y_CORALINE - 40, 0.3, False)

    return lienzo


def crear_oscuridad() -> pygame.Surface:

    """CAPA NEGRA CASI OPACA, CON UN POQUITO MENOS EN EL ESCENARIO (DONDE ESTA LA CRIATURA)."""

    capa = pygame.Surface((ANCHO, ALTO), pygame.SRCALPHA)
    capa.fill((4, 4, 10, 200))
    pygame.draw.ellipse(capa, (4, 4, 10, 140), (420, 120, 220, 140))
    pygame.draw.ellipse(capa, (4, 4, 10, 160), (X_CORALINE - 40, 250, 80, 110))

    return capa


def avance(tiempo: float) -> int:

    """CUANTO SE HA ARRASTRADO HACIA CORALINE (HASTA 70 PIXELES), MUY DESPACIO."""

    fase = tiempo % CICLO

    if fase < 7:
        return int(fase / 7 * 70)

    return int((1 - (fase - 7) / 2) * 70)


def dibujar_rastro(lienzo: pygame.Surface, tiempo: float) -> None:

    """EL RASTRO MOJADO QUE DEJA EN LA TARIMA, CON BRILLITOS."""

    largo = avance(tiempo)
    y = teatro_partes.Y_ESCENARIO - 2

    if largo < 4:
        return

    capa = pygame.Surface((ANCHO, ALTO), pygame.SRCALPHA)
    pygame.draw.rect(capa, (150, 160, 170, 90), (teatro_partes.X_CRIATURA - 30 - largo, y, largo + 20, 3))
    lienzo.blit(capa, (0, 0))

    for i in range(5):
        x = teatro_partes.X_CRIATURA - 30 - largo + (i * 17 + int(tiempo * 8)) % max(largo, 1)
        lienzo.set_at((x, y), (230, 236, 250))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()
        CAPAS["oscuridad"] = crear_oscuridad()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    dibujar_rastro(lienzo, tiempo)
    teatro_abandonado.dibujar_criatura(lienzo, tiempo, avance(tiempo))
    lienzo.blit(CAPAS["oscuridad"], (0, 0))

    # LO QUE BRILLA EN LO OSCURO: LOS OJOS DE LOS PERROS Y EL "CHAP" DEL ARRASTRE
    teatro_abandonado.dibujar_ojos_perros(lienzo, tiempo, (220, 220, 160))

    if math.sin(tiempo * 2.5) > 0.6:
        detalles_ramas.ondas(lienzo, (teatro_partes.X_CRIATURA - 40 - avance(tiempo), teatro_partes.Y_ESCENARIO - 6),
                             tiempo * 2, (150, 160, 190), False, 2, 0.6)

    detalles_ramas.gotita(lienzo, X_CORALINE - 12, Y_CORALINE - 86)
    partes_ramas.orillas(lienzo)

    mostrar(ventana, lienzo)
