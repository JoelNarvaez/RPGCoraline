"""FONDO DIBUJADO CON CODIGO: CORALINE YA TIENE LA LLAVE NEGRA.

La misma cocina de cocina_sola.py, pero ahora la silla esta trepada encima
de la mesa, chueca, y en el marco de la puerta solo queda el clavo. Coraline
ya bajo y aprieta la llave en la mano: esta helada. Se usa en cap01_r19.

Lo que se mueve: el segundero del reloj, el brillo de la llave, un vaho frio
que sale de ella y el polvo en la luz de la ventana.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO
from interfaz.fondos.pintura import capa_vacia, pegar_con_contorno, brillo, orillas_oscuras, mostrar
from interfaz.fondos import cocina_sola
from interfaz.fondos import personajes

Y_PISO = cocina_sola.Y_PISO
MESA = pygame.Rect(530, 254, 60, 6)       # la tabla de la mesa
X_CORALINE = 476
LLAVE = (X_CORALINE + 20, Y_PISO - 28)     # en su mano, con los dientes hacia arriba

CAPAS = {}


def dibujar_mesa_con_silla(lienzo: pygame.Surface) -> None:

    """MESITA DE LA COCINA CON LA SILLA ENCIMA, UN POCO CHUECA."""

    capa = capa_vacia()

    pygame.draw.rect(capa, (150, 100, 64), MESA)
    for x in [MESA.x + 3, MESA.right - 6]:
        pygame.draw.rect(capa, (120, 80, 52), (x, MESA.bottom, 3, Y_PISO - MESA.bottom))

    # LA SILLA (LA MISMA DE cocina_sola.py) INCLINADA ENCIMA DE LA MESA
    silla = pygame.Surface((34, 50), pygame.SRCALPHA)
    pygame.draw.rect(silla, (120, 76, 48), (2, 42, 30, 5))
    pygame.draw.rect(silla, (120, 76, 48), (28, 0, 4, 44))
    pygame.draw.line(silla, (96, 60, 40), (4, 46), (4, 49), 3)
    pygame.draw.line(silla, (96, 60, 40), (30, 46), (30, 49), 3)

    silla = pygame.transform.rotate(silla, -6)
    capa.blit(silla, (MESA.x + 14, MESA.y - silla.get_height() + 2))

    pegar_con_contorno(lienzo, capa)


def dibujar_llave(lienzo: pygame.Surface) -> None:

    """LA LLAVE NEGRA EN LA MANO DE CORALINE, CON EL ARO ABAJO Y LOS DIENTES ARRIBA."""

    x, y = LLAVE

    pygame.draw.circle(lienzo, (16, 14, 18), (x, y + 4), 5)
    pygame.draw.circle(lienzo, personajes.PIEL_CHIBI, (x, y + 4), 2)
    pygame.draw.rect(lienzo, (16, 14, 18), (x - 1, y - 18, 3, 20))
    pygame.draw.rect(lienzo, (16, 14, 18), (x + 2, y - 18, 5, 3))
    pygame.draw.rect(lienzo, (16, 14, 18), (x + 2, y - 13, 4, 3))


def crear_fijo() -> pygame.Surface:

    lienzo = pygame.Surface((ANCHO, ALTO))

    cocina_sola.dibujar_cocina(lienzo, False)
    dibujar_mesa_con_silla(lienzo)

    personajes.dibujar_coraline_chica(lienzo, X_CORALINE, Y_PISO + 4, True)
    dibujar_llave(lienzo)

    brillo(lienzo, (431, 140), 120, (210, 220, 230), 45)
    orillas_oscuras(lienzo)

    return lienzo


# --------------------------------------------------
# LO QUE SE MUEVE
# --------------------------------------------------

def dibujar_frio(lienzo: pygame.Surface, tiempo: float) -> None:

    """UN VAHO AZULITO QUE SUBE DE LA LLAVE: ESTA MAS FRIA DE LO QUE DEBERIA."""

    for k in range(5):

        fase = (tiempo * 0.5 + k / 5) % 1
        x = LLAVE[0] + 1 + int(math.sin(tiempo * 2 + k) * 4)
        y = LLAVE[1] - 20 - int(fase * 20)

        if fase < 0.7:
            lienzo.set_at((x, y), (190, 220, 246))


def dibujar_destello(lienzo: pygame.Surface, tiempo: float) -> None:

    """LA LLAVE BRILLA CADA 3 SEGUNDOS."""

    fase = tiempo % 3

    if fase < 0.4:
        tamano = 1 + int((0.2 - abs(fase - 0.2)) * 20)
        x, y = LLAVE[0] + 4, LLAVE[1] - 16
        pygame.draw.line(lienzo, (255, 250, 220), (x - tamano, y), (x + tamano, y))
        pygame.draw.line(lienzo, (255, 250, 220), (x, y - tamano), (x, y + tamano))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    cocina_sola.dibujar_reloj(lienzo, tiempo)
    cocina_sola.dibujar_polvo(lienzo, tiempo)
    dibujar_frio(lienzo, tiempo)
    dibujar_destello(lienzo, tiempo)

    mostrar(ventana, lienzo)
