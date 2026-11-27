"""FONDO DIBUJADO CON CODIGO: "SEGURO FUERON AL CINE".

La misma puerta de spink_bata.py, pero ya mas cerrada: la señorita Spink
bosteza con la boca muy abierta, tiene la mano en la perilla y en una nube
se imagina a los papas de Coraline en el cine (una pantalla y dos cabecitas
con palomitas). Coraline la mira con una gotita de nervios. Se usa en
cap05_r09.

Lo que se mueve: el bostezo (la boca se abre y se cierra), las "Z" de sueño
y la pantalla del cine de la nube que parpadea.
"""

import math

import pygame

from interfaz.fondos.pintura import orillas_oscuras, mostrar
from interfaz.fondos import spink_bata
from interfaz.fondos import personajes
from interfaz.fondos import detalles_ramas

Y_PISO = spink_bata.Y_PISO
X_SPINK = spink_bata.X_SPINK
NUBE = pygame.Rect(470, 60, 100, 64)

CAPAS = {}


def dibujar_cine(lienzo: pygame.Surface, tiempo: float) -> None:

    """DENTRO DE LA NUBE: UNA PANTALLA DE CINE QUE PARPADEA Y DOS CABECITAS CON PALOMITAS."""

    pantalla = pygame.Rect(NUBE.x + 24, NUBE.y + 14, 52, 24)
    luz = 200 + int(math.sin(tiempo * 6) * 40)
    pygame.draw.rect(lienzo, (60, 50, 70), pantalla.inflate(4, 4))
    pygame.draw.rect(lienzo, (luz, luz, 250), pantalla)

    for i, color in enumerate([(70, 48, 36), (120, 70, 50)]):
        x = NUBE.x + 38 + i * 22
        pygame.draw.circle(lienzo, color, (x, NUBE.y + 46), 6)
        pygame.draw.rect(lienzo, (60, 50, 70), (x - 7, NUBE.y + 50, 14, 6))

    pygame.draw.rect(lienzo, (220, 60, 60), (NUBE.x + 46, NUBE.y + 44, 6, 8))
    for dx in (0, 2, 4):
        pygame.draw.circle(lienzo, (250, 240, 200), (NUBE.x + 47 + dx, NUBE.y + 43), 2)


def crear_fijo() -> pygame.Surface:

    lienzo = spink_bata.crear_escena(0.45)
    CAPAS["spink"] = spink_bata.spink_en_bata()

    detalles_ramas.nube(lienzo, NUBE, (X_SPINK - 6, 140))
    orillas_oscuras(lienzo)

    return lienzo


def dibujar_bostezo(lienzo: pygame.Surface, tiempo: float) -> None:

    """LA BOCA SE ABRE GRANDOTA EN UN BOSTEZO (CADA 4 SEGUNDOS) Y SALEN LAS "Z"."""

    ojos = personajes.ojos_spink(X_SPINK)
    boca_x = (ojos[0][0] + ojos[1][0]) // 2
    boca_y = ojos[0][1] + 9

    abre = math.sin((tiempo % 4) / 4 * math.pi)
    alto = 2 + int(abre * 5)
    pygame.draw.ellipse(lienzo, (90, 30, 40), (boca_x - 3, boca_y, 7, alto))

    for i in range(3):
        fase = (tiempo * 0.5 + i / 3) % 1
        x = boca_x + 14 + int(fase * 16)
        y = boca_y - 10 - int(fase * 26)
        detalles_ramas.letras(lienzo, "Z", x, y, (220, 220, 250), 1 + (i == 2))


def dibujar_mano_perilla(lienzo: pygame.Surface) -> None:

    """LA MANO DE SPINK YA EN LA PERILLA, LISTA PARA CERRAR."""

    x = spink_bata.PUERTA.right - int(spink_bata.PUERTA.width * 0.55) - 2
    y = spink_bata.PUERTA.centery + 6
    pygame.draw.line(lienzo, spink_bata.BATA, (X_SPINK + 14, y - 24), (x, y), 4)
    pygame.draw.circle(lienzo, detalles_ramas.COLOR_CONTORNO, (x, y), 4)
    pygame.draw.circle(lienzo, personajes.SPINK_PIEL, (x, y), 3)


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    lienzo.blit(CAPAS["spink"], (0, 0))
    spink_bata.dibujar_ojos_dormidos(lienzo, X_SPINK)
    dibujar_mano_perilla(lienzo)
    dibujar_bostezo(lienzo, tiempo)
    dibujar_cine(lienzo, tiempo)

    if tiempo % 3 < 2:
        detalles_ramas.gotita(lienzo, spink_bata.X_CORALINE - 12, Y_PISO - 84)

    mostrar(ventana, lienzo)
