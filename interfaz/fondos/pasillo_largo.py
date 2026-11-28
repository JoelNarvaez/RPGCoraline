"""FONDO DIBUJADO CON CODIGO: EL PASILLO ES MAS LARGO DE REGRESO.

El salon con la puerta abierta al pasillo de piedra (pasillo_oscuro.py),
volteado como en las otras ramas del regreso. Coraline sale corriendo del
pasillo, pero el pasillo se estira detras de ella (sus marcos se separan,
como si se alargara). El olor de la comida la persigue en rizos calidos, y
desde el fondo la otra madre la llama: "¡SE TE ENFRIA!". Se usa en
cap03_r05.

Lo que se mueve: Coraline corriendo con saltitos y rayas, los marcos del
pasillo que se estiran, los rizos de olor que la siguen y el globo.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, mezclar, mostrar
from interfaz.fondos import personajes
from interfaz.fondos import pasillo_oscuro
from interfaz.fondos import detalles_ramas
from interfaz.fondos import partes_ramas

Y_PISO = pasillo_oscuro.Y_PISO
HUECO = pasillo_oscuro.HUECO
FONDO = pasillo_oscuro.FONDO_PASILLO
X_CORALINE = 456

CAPAS = {}


def crear_fijo() -> pygame.Surface:

    lienzo = pygame.Surface((ANCHO, ALTO))
    pasillo_oscuro.dibujar_salon(lienzo)
    pasillo_oscuro.dibujar_pasillo(lienzo)
    partes_ramas.orillas(lienzo)

    return lienzo


def dibujar_estiron(lienzo: pygame.Surface, tiempo: float) -> None:

    """MARCOS CLAROS QUE SALEN DEL FONDO HACIA LA PUERTA: EL PASILLO SE ESTIRA."""

    for i in range(4):
        avance = (tiempo * 0.5 + i / 4) % 1
        rect = pygame.Rect(
            int(FONDO.x + (HUECO.x - FONDO.x) * avance),
            int(FONDO.y + (HUECO.y - FONDO.y) * avance),
            int(FONDO.width + (HUECO.width - FONDO.width) * avance),
            int(FONDO.height + (HUECO.height - FONDO.height) * avance))
        pygame.draw.rect(lienzo, mezclar((10, 10, 14), (110, 100, 100), avance), rect, 1)


def dibujar_olor(lienzo: pygame.Surface, tiempo: float) -> None:

    for i in range(3):
        fase = (tiempo * 0.5 + i / 3) % 1
        x = int(FONDO.centerx + (X_CORALINE + 30 - FONDO.centerx) * fase)
        y = int(FONDO.centery + (Y_PISO - 60 - FONDO.centery) * fase) + int(math.sin(fase * 10 + i) * 4)
        capa = pygame.Surface((ANCHO, ALTO), pygame.SRCALPHA)
        pygame.draw.lines(capa, (250, 200, 120, int(200 * (1 - fase))), False,
                          [(x + k * 3, y + int(math.sin(k + tiempo * 4) * 2)) for k in range(6)], 2)
        lienzo.blit(capa, (0, 0))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()
    dibujar_estiron(lienzo, tiempo)
    pasillo_oscuro.dibujar_luz(lienzo, tiempo)

    salto = int(abs(math.sin(tiempo * 9)) * 3)
    personajes.dibujar_coraline_chica(lienzo, X_CORALINE, Y_PISO - salto, False)
    detalles_ramas.lineas_movimiento(lienzo, X_CORALINE + 22, Y_PISO - 70 - salto, 50, False, (200, 210, 214))

    dibujar_olor(lienzo, tiempo)

    if tiempo % 5 > 1.5:
        partes_ramas.globo_con_letras(lienzo, (FONDO.centerx + 30, FONDO.y - 40), "¡SE TE ENFRÍA!", (FONDO.centerx, FONDO.y))

    mostrar(ventana, lienzo)
