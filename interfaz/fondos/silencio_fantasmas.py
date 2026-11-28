"""FONDO DIBUJADO CON CODIGO: LOS FANTASMAS SE CALLAN Y SE DAN LA VUELTA.

El hueco de hueco_espejo.py visto de cerca (al doble). Coraline les dijo que
la dejaran en paz: los tres fantasmas se alejan de espaldas, cada vez mas
apagados, y el silencio se vuelve frio. Se usa en cap07_r02.

Lo que se mueve: la luz de los fantasmas baja y sube muy despacio, la
escarcha crece en el vidrio y el aliento de Coraline se ve en el frio.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO
from interfaz.fondos.pintura import mostrar
from interfaz.fondos import hueco_espejo
from interfaz.fondos import personajes
from interfaz.fondos import detalles_ramas
from interfaz.fondos import partes_ramas

Y_PISO = hueco_espejo.Y_PISO
VIDRIO = hueco_espejo.VIDRIO
X_CORALINE = 504
BOCA = (X_CORALINE + 12, Y_PISO - 62)
FANTASMAS = [("pequeno", 466, 214), ("capa", 552, 184), ("cofia", 584, 192)]
ACERCAMIENTO = (280, 135)

CAPAS = {}
ESPALDAS = {}


def de_espaldas(quien: str) -> pygame.Surface:

    """EL FANTASMA VISTO DE ESPALDAS: SIN CARA (LA CABEZA LISA) Y UN POCO MAS OSCURO."""

    if quien not in ESPALDAS:

        sprite = hueco_espejo.sprite_fantasma(quien).copy()
        cara = (20, 40) if quien == "pequeno" else (20, 15)
        pygame.draw.ellipse(sprite, hueco_espejo.COLOR_FANTASMA_SOMBRA, (cara[0] - 6, cara[1] - 4, 12, 12))
        ESPALDAS[quien] = detalles_ramas.tenir(sprite, (60, 70, 110), 0.25)

    return ESPALDAS[quien]


def crear_fijo() -> pygame.Surface:

    lienzo = pygame.Surface((ANCHO, ALTO))

    hueco_espejo.dibujar_hueco(lienzo, 0.6)
    personajes.dibujar_coraline_chica(lienzo, X_CORALINE, Y_PISO, True)

    # TODO SE VE MAS FRIO
    detalles_ramas.oscurecer(lienzo, (20, 30, 60, 50))

    return lienzo


def dibujar_fantasmas(lienzo: pygame.Surface, tiempo: float) -> None:

    for i in range(len(FANTASMAS)):

        quien, x, y = FANTASMAS[i]
        sprite = de_espaldas(quien).copy()
        sprite.set_alpha(50 + int((math.sin(tiempo * 0.5 + i) + 1) * 30))

        flota = int(math.sin(tiempo * 0.9 + i * 2) * 2)
        lienzo.blit(sprite, (x - sprite.get_width() // 2, y + flota))


def dibujar_escarcha(lienzo: pygame.Surface, tiempo: float) -> None:

    """CRISTALITOS DE HIELO QUE CRECEN DESDE LAS ORILLAS DEL VIDRIO (CICLO DE 8 s)."""

    crece = min(1.0, (tiempo % 8) / 6)
    color = (200, 220, 250)

    for i in range(7):
        y = VIDRIO.y + 8 + i * 14
        largo = int(crece * (3 + (i * 5) % 6))
        lado = -1 if i % 2 == 0 else 1
        x = VIDRIO.x + 3 + lado * 2
        pygame.draw.line(lienzo, color, (x, y), (x + lado * largo, y - largo // 2))
        if largo > 3:
            pygame.draw.line(lienzo, color, (x + lado * 2, y - 1), (x + lado * 3, y - 4))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    dibujar_fantasmas(lienzo, tiempo)
    dibujar_escarcha(lienzo, tiempo)
    partes_ramas.vaho(lienzo, BOCA, tiempo, True)

    mostrar(ventana, partes_ramas.acercar(lienzo, ACERCAMIENTO[0], ACERCAMIENTO[1]))
