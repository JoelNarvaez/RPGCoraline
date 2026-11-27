"""FONDO DIBUJADO CON CODIGO: LA MANO DE LA OTRA MADRE SABE A POLVO Y A CERA.

El mismo acercamiento rojizo de dedos_largos.py. Coraline le muerde la mano
a la otra madre con todas sus fuerzas (su cara agrandada, con los dientes
encajados en el dorso). La mano ni se mueve: brilla como cera y suelta
polvito gris. Se usa en cap06_r18.

Lo que se mueve: Coraline aprieta la mordida (tiembla), el polvito sube y se
borra y un brillo de cera recorre la mano.
"""

import math

import pygame

from interfaz.fondos.pintura import COLOR_CONTORNO, orillas_oscuras, mostrar
from interfaz.fondos import dedos_largos
from interfaz.fondos import personajes

MUNECA = (430, 214)
FACTOR = 3
CARA = (520, 120)                 # donde se pega la cara agrandada de Coraline

CAPAS = {}


def crear_fijo() -> pygame.Surface:

    lienzo = dedos_largos.crear_fondo_cerca().copy()

    # EL BRAZO DE LA OTRA MADRE, ENTRANDO POR LA IZQUIERDA
    pygame.draw.line(lienzo, COLOR_CONTORNO, (300, 240), MUNECA, 30)
    pygame.draw.line(lienzo, dedos_largos.VESTIDO, (300, 240), MUNECA, 26)

    dedos_largos.dibujar_mano(lienzo, MUNECA, -0.12, 120, 0.1)

    # LA CARA DE CORALINE (SIN EL CUERPO) MORDIENDO EL DORSO DE LA MANO
    cabeza = personajes.sprite_coraline_chica(False).subsurface(pygame.Rect(0, 0, 38, 40)).copy()
    CAPAS["cara"] = pygame.transform.scale(cabeza, (38 * FACTOR, 40 * FACTOR))

    orillas_oscuras(lienzo)

    return lienzo


def dibujar_polvo(lienzo: pygame.Surface, tiempo: float) -> None:

    """POLVITO GRIS QUE SALE DE LA MORDIDA Y SUBE."""

    for i in range(14):
        fase = (tiempo * 0.6 + i / 14) % 1
        x = 500 + int(math.sin(i * 2.1 + tiempo) * 18) + i % 5
        y = 200 - int(fase * 80)
        gris = 150 + i * 5
        if fase < 0.9:
            pygame.draw.rect(lienzo, (gris, gris, gris), (x, y, 3, 3))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    # BRILLO DE CERA QUE RECORRE LA MANO
    fase = (tiempo * 0.5) % 1
    x = int(MUNECA[0] + fase * 140)
    pygame.draw.line(lienzo, (255, 250, 240), (x, MUNECA[1] - 8), (x + 12, MUNECA[1] - 10), 2)

    temblor = int(math.sin(tiempo * 30) * 1)
    lienzo.blit(CAPAS["cara"], (CARA[0] + temblor, CARA[1]))

    # LOS DIENTES ENCAJADOS: DOS FILITAS BLANCAS EN LA ORILLA DE LA MANO
    for i in range(4):
        pygame.draw.rect(lienzo, (250, 250, 250), (CARA[0] + 6 + i * 5 + temblor, CARA[1] + 92, 4, 5))
        pygame.draw.rect(lienzo, COLOR_CONTORNO, (CARA[0] + 6 + i * 5 + temblor, CARA[1] + 92, 4, 5), 1)

    dibujar_polvo(lienzo, tiempo)

    mostrar(ventana, lienzo)
