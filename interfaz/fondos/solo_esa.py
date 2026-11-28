"""FONDO DIBUJADO CON CODIGO: "SOLO TENIA ESA". LA SENORITA SPINK SE RIE.

La sala de las actrices con la comoda abierta (piedra_spink.py). Coraline
pidio otra piedra para su mama. La senorita Spink se rie ("JA JA") y
enseña el cajon de la comoda: vacio, solo con telaranas (solo tenia esa).
Coraline guarda la piedra en el bolsillo. Se usa en cap02_r24.

Lo que se mueve: las risas que brincan, una telaranita del cajon que se
mece, el destello de la piedra de Coraline y los ojos de Spink.
"""

import math

import pygame

from interfaz.fondos.pintura import capa_vacia, pegar_con_contorno, mostrar
from interfaz.fondos import personajes
from interfaz.fondos import piedra_spink
from interfaz.fondos import detalles_ramas
from interfaz.fondos import sala_ramas
from interfaz.fondos import piedra

X_SPINK = piedra_spink.X_SPINK
COMODA = piedra_spink.COMODA
PIEDRA = (sala_ramas.X_CORALINE + 10, sala_ramas.Y_PISO - 40)
CAJON = pygame.Rect(COMODA.x + 4, COMODA.y - 8, COMODA.width - 8, 12)

CAPAS = {}


def crear_fijo() -> pygame.Surface:

    lienzo = sala_ramas.crear_sala("normal", "normal", False, False, x_spink=X_SPINK, x_forcible=0)
    capa = capa_vacia()
    piedra_spink.dibujar_comoda(capa)
    pegar_con_contorno(lienzo, capa)

    # EL CAJON ABIERTO Y VACIO, CON UNA TELARANITA EN LA ESQUINA
    pygame.draw.rect(lienzo, (40, 26, 26), CAJON.inflate(-4, -4))
    pygame.draw.line(lienzo, (210, 210, 214), CAJON.inflate(-4, -4).topleft, (CAJON.x + 10, CAJON.y + 8))
    pygame.draw.line(lienzo, (210, 210, 214), (CAJON.x + 2, CAJON.y + 6), (CAJON.x + 8, CAJON.y + 2))

    piedra.dibujar_piedra(lienzo, PIEDRA[0], PIEDRA[1], 2, 3, 0)

    return lienzo


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()
    personajes.dibujar_ojos_spink(lienzo, X_SPINK, tiempo, False)

    for i in range(2):
        brinco = int(abs(math.sin(tiempo * 6 + i)) * 4)
        detalles_ramas.letras(lienzo, "JA", X_SPINK - 20 + i * 22, 128 - i * 10 - brinco, (240, 140, 170), 2)

    # LA TELARANITA SE MECE CON EL AIRE DEL CAJON
    mece = int(math.sin(tiempo * 2) * 2)
    pygame.draw.line(lienzo, (220, 220, 226), (CAJON.right - 8, CAJON.y + 2), (CAJON.right - 6 + mece, CAJON.y + 7))

    if math.sin(tiempo * 2.5) > 0.5:
        for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            pygame.draw.line(lienzo, (200, 255, 230), (PIEDRA[0] + dx * 6, PIEDRA[1] + dy * 6),
                             (PIEDRA[0] + dx * 9, PIEDRA[1] + dy * 9))

    mostrar(ventana, lienzo)
