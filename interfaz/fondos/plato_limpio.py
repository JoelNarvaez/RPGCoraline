"""FONDO DIBUJADO CON CODIGO: UN PLATO DEMASIADO LIMPIO.

Muy de cerca, sobre el mantel de la otra cocina (el fondo desenfocado de
aguja_cerca.py): el plato quedo limpio, brillante, como si nadie hubiera
comido, con los cubiertos acomodados. A la derecha, la cara de Coraline (la
de personajes.py agrandada) con la boca chueca y una rayita verde: siente un
sabor raro. Se usa en cap06_r09.

Lo que se mueve: los destellos del plato y la rayita del sabor raro que se
retuerce.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, COLOR_CONTORNO, orillas_oscuras, mostrar
from interfaz.fondos import aguja_cerca
from interfaz.fondos import personajes

PLATO = pygame.Rect(410, 236, 156, 64)
FACTOR = 3
CARA = (ANCHO - 118, aguja_cerca.Y_MESA - 44 * 3 + 20)      # donde se pega la cara agrandada

CAPAS = {}


def dibujar_plato(lienzo: pygame.Surface) -> None:

    """EL PLATO BLANCO VISTO DE LADO, CON SU ORILLA AZUL, UN TENEDOR Y UN CUCHILLO."""

    pygame.draw.ellipse(lienzo, (150, 120, 110), PLATO.move(0, 8))
    pygame.draw.ellipse(lienzo, COLOR_CONTORNO, PLATO.inflate(4, 4))
    pygame.draw.ellipse(lienzo, (248, 248, 250), PLATO)
    pygame.draw.ellipse(lienzo, (120, 150, 200), PLATO.inflate(-14, -10), 2)
    pygame.draw.ellipse(lienzo, (236, 238, 244), PLATO.inflate(-40, -26))

    for dx, largo in [(-96, 70), (92, 74)]:
        x = PLATO.centerx + dx
        pygame.draw.rect(lienzo, COLOR_CONTORNO, (x - 3, PLATO.y - 6, 7, largo + 2))
        pygame.draw.rect(lienzo, (210, 214, 224), (x - 2, PLATO.y - 5, 5, largo))
    for i in range(3):
        pygame.draw.line(lienzo, (210, 214, 224), (PLATO.centerx - 98 + i * 2, PLATO.y - 14), (PLATO.centerx - 98 + i * 2, PLATO.y - 6))


def crear_fijo() -> pygame.Surface:

    lienzo = aguja_cerca.crear_fondo_cerca().copy()
    dibujar_plato(lienzo)

    # LA CARA DE CORALINE, MUY DE CERCA, ASOMADA POR LA DERECHA (MIRANDO AL PLATO)
    cabeza = personajes.sprite_coraline_chica(False).subsurface(pygame.Rect(0, 0, 38, 44)).copy()
    grande = pygame.transform.scale(cabeza, (38 * FACTOR, 44 * FACTOR))
    # SOLO SE VE LO QUE QUEDA ARRIBA DE LA MESA (SE ASOMA DETRAS DEL MANTEL)
    lienzo.blit(grande, CARA, (0, 0, grande.get_width(), aguja_cerca.Y_MESA - CARA[1]))

    orillas_oscuras(lienzo)

    return lienzo


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    for i, (x, y) in enumerate([(PLATO.x + 40, PLATO.y + 18), (PLATO.right - 50, PLATO.y + 40), (PLATO.centerx, PLATO.y + 12)]):
        fuerza = math.sin(tiempo * 3 + i * 2)
        if fuerza > 0.2:
            largo = int(4 + fuerza * 6)
            pygame.draw.line(lienzo, (255, 255, 255), (x - largo, y), (x + largo, y), 2)
            pygame.draw.line(lienzo, (255, 255, 255), (x, y - largo), (x, y + largo), 2)

    # LA BOCA CHUECA Y LA RAYITA VERDE DEL SABOR RARO
    boca = (CARA[0] + 9 * FACTOR, CARA[1] + 39 * FACTOR)
    puntos = [(boca[0] - 12 + i * 4, boca[1] + int(math.sin(tiempo * 6 + i) * 2)) for i in range(7)]
    pygame.draw.lines(lienzo, (120, 50, 60), False, puntos, 3)
    ola = [(boca[0] - 30 + i * 5, boca[1] - 30 + int(math.sin(tiempo * 4 + i) * 3)) for i in range(6)]
    pygame.draw.lines(lienzo, (110, 190, 90), False, ola, 3)

    mostrar(ventana, lienzo)
