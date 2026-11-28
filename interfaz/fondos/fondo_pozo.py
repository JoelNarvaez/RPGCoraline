"""FONDO DIBUJADO CON CODIGO: UNA PIEDRITA AL POZO... Y EL RUIDO NUNCA LLEGA.

El prado de atras de la casa (jardin_pozo.py) en una tarde nublada, con el
pozo viejo abierto. Coraline, inclinada en la orilla, deja caer una piedrita
y cuenta en voz baja: "1", "2", "3"... los numeros salen y se quedan
esperando un ruido que no llega. Del pozo sube aire frio (nubecitas palidas)
y a Coraline se le eriza la piel. Se usa en cap01_r02.

Lo que se mueve (ciclo de 6 s): la piedrita que cae y se pierde en lo negro,
los numeros que aparecen uno por uno, el aire frio que sube y el pasto alto.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, mostrar
from interfaz.fondos import personajes
from interfaz.fondos import jardin_pozo
from interfaz.fondos import detalles_ramas
from interfaz.fondos import partes_ramas

Y_PISO = jardin_pozo.Y_PISO
POZO = (566, 306)
ANCHO_POZO = 110
X_CORALINE = 488
MANO = (X_CORALINE + 22, Y_PISO - 46)

CAPAS = {}


def crear_fijo() -> pygame.Surface:

    lienzo = pygame.Surface((ANCHO, ALTO))
    jardin_pozo.dibujar_cielo(lienzo, "tarde")
    jardin_pozo.dibujar_prado(lienzo, "tarde")
    detalles_ramas.oscurecer(lienzo, (60, 70, 90, 70))
    jardin_pozo.dibujar_pozo(lienzo, POZO, ANCHO_POZO, "abierto")
    personajes.dibujar_coraline_chica(lienzo, X_CORALINE, Y_PISO + 4, True)
    partes_ramas.orillas(lienzo)

    return lienzo


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000
    fase = tiempo % 6

    lienzo = CAPAS["fijo"].copy()

    # LA PIEDRITA: CAE DESDE LA MANO HASTA LA BOCA DEL POZO Y SE PIERDE
    if fase < 1.2:
        caida = fase / 1.2
        x = int(MANO[0] + (POZO[0] - 10 - MANO[0]) * caida)
        y = int(MANO[1] + (POZO[1] - MANO[1]) * caida * caida)
        pygame.draw.rect(lienzo, (120, 120, 126), (x - 1, y - 1, 3, 3))

    # LOS NUMEROS: UNO, DOS, TRES... ESPERANDO EL RUIDO
    for i, numero in enumerate(["1", "2", "3", "..."]):
        if fase > 1.2 + i * 0.9:
            detalles_ramas.letras(lienzo, numero, X_CORALINE + 14 + i * 12, Y_PISO - 112 - i * 4, (250, 244, 220), 2)

    # AIRE FRIO QUE SUBE DEL POZO
    for i in range(3):
        sube = (tiempo * 0.4 + i / 3) % 1
        capa = pygame.Surface((24, 12), pygame.SRCALPHA)
        pygame.draw.ellipse(capa, (220, 230, 250, int(110 * (1 - sube))), capa.get_rect())
        lienzo.blit(capa, (POZO[0] - 20 + i * 10 + int(math.sin(sube * 6 + i) * 4), POZO[1] - 20 - int(sube * 40)))

    jardin_pozo.dibujar_pasto_alto(lienzo, tiempo, 400, ANCHO, ALTO, (70, 100, 60))

    if fase > 3:
        for i in range(3):
            y = Y_PISO - 60 + i * 9
            pygame.draw.line(lienzo, (230, 236, 250), (X_CORALINE - 24, y), (X_CORALINE - 28, y + 2))

    mostrar(ventana, lienzo)
