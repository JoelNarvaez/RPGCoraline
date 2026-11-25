"""FONDO DIBUJADO CON CODIGO: CORALINE COLGADA DEL BORDE DEL POZO.

El prado con el pozo viejo (las partes de jardin_pozo.py), de cerca y en
una tarde nublada. Coraline se inclino de mas: la orilla se desmorono y quedo
colgando por dentro, agarrada de un manojo de hierba. Solo se le ven la
cabeza y las manos asomandose por la orilla. Se usa en cap01_r11.

Lo que se mueve: pedacitos de ladrillo que caen al pozo y desaparecen en lo
negro, la hierba que se estira con su peso y una gota de sudor.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO
from interfaz.fondos.pintura import COLOR_CONTORNO
from interfaz.fondos.pintura import mezclar, orillas_oscuras, mostrar
from interfaz.fondos import jardin_pozo
from interfaz.fondos import personajes

POZO = (530, 296)
ANCHO_POZO = 130
FILAS_CORALINE = 34        # cuantas filas del sprite se asoman (la cabeza)

CAPAS = {}


def boca() -> pygame.Rect:

    """LA BOCA NEGRA DEL POZO (LA MISMA CUENTA QUE HACE jardin_pozo.dibujar_pozo)."""

    alto = ANCHO_POZO // 3
    aro = pygame.Rect(POZO[0] - ANCHO_POZO // 2, POZO[1] - alto // 2, ANCHO_POZO, alto)

    return aro.inflate(-10, -6)


def dibujar_coraline(lienzo: pygame.Surface) -> None:

    """SOLO LA CABEZA DE CORALINE SE ASOMA POR LA ORILLA DE ENFRENTE (EL CUERPO ESTA DENTRO DEL POZO)."""

    sprite = personajes.sprite_coraline_chica(True)
    arriba = sprite.subsurface((0, 0, sprite.get_width(), FILAS_CORALINE))

    x = POZO[0] - sprite.get_width() // 2
    y = boca().bottom - FILAS_CORALINE + 2

    lienzo.blit(arriba, (x, y))

    # CEJAS DE SUSTO ENCIMA DE LOS OJOS
    pygame.draw.line(lienzo, COLOR_CONTORNO, (x + 21, y + 14), (x + 25, y + 12))
    pygame.draw.line(lienzo, COLOR_CONTORNO, (x + 30, y + 12), (x + 34, y + 14))


def dibujar_manos(lienzo: pygame.Surface, tension: int) -> None:

    """LAS MANGAS SALEN DE LO NEGRO Y LAS MANOS SE AGARRAN DE LA HIERBA DE LA ORILLA. tension LA ESTIRA."""

    y = boca().bottom

    for x, codo in [(POZO[0] - 26, POZO[0] - 16), (POZO[0] + 26, POZO[0] + 16)]:

        # MANGA AMARILLA DESDE DENTRO DEL POZO HASTA LA MANO
        pygame.draw.line(lienzo, COLOR_CONTORNO, (codo, y + 1), (x, y - 3 + tension), 7)
        pygame.draw.line(lienzo, personajes.CORALINE_COLORES["B"], (codo, y + 1), (x, y - 3 + tension), 5)

        # MANOJO DE HIERBA QUE CRECE EN LA ORILLA Y SE ESTIRA HACIA LA MANO
        for k in range(5):
            pygame.draw.line(lienzo, (70, 110, 50), (x - 6 + k * 3, y + 10), (x - 2 + k, y - 4 + tension), 1)

        pygame.draw.circle(lienzo, COLOR_CONTORNO, (x, y - 3 + tension), 4)
        pygame.draw.circle(lienzo, personajes.PIEL_CHIBI, (x, y - 3 + tension), 3)


def crear_fijo() -> pygame.Surface:

    lienzo = pygame.Surface((ANCHO, ALTO))

    jardin_pozo.dibujar_cielo(lienzo, "tarde")
    jardin_pozo.dibujar_prado(lienzo, "tarde")

    # NUBES QUE TAPAN EL SOL: VA A LLOVER
    nublado = pygame.Surface((ANCHO, jardin_pozo.Y_PISO - 60), pygame.SRCALPHA)
    nublado.fill((110, 116, 130, 90))
    lienzo.blit(nublado, (0, 0))

    jardin_pozo.dibujar_pozo(lienzo, POZO, ANCHO_POZO, "abierto")

    # EL PEDAZO DE ORILLA QUE SE DESMORONO: UN HUECO EN LA PIEDRA
    hueco = boca()
    pygame.draw.ellipse(lienzo, (6, 6, 10), (hueco.centerx - 22, hueco.bottom - 6, 44, 12))

    dibujar_coraline(lienzo)

    orillas_oscuras(lienzo)

    return lienzo


# --------------------------------------------------
# LO QUE SE MUEVE
# --------------------------------------------------

def dibujar_pedacitos(lienzo: pygame.Surface, tiempo: float) -> None:

    """PEDACITOS DE LADRILLO QUE SE SUELTAN DE LA ORILLA Y CAEN A LO NEGRO."""

    abajo = boca()

    for k in range(4):

        fase = (tiempo * 0.7 + k * 0.27) % 1
        x = abajo.centerx - 20 + k * 13 + int(math.sin(k * 3) * 4)
        y = abajo.bottom - 4 - int(fase * fase * 26)

        # CAEN HACIA ADENTRO (HACIA ARRIBA EN LA PANTALLA) Y SE OSCURECEN
        color = mezclar((150, 70, 54), (6, 6, 10), fase)
        pygame.draw.rect(lienzo, color, (x, y, 2, 2))


def dibujar_sudor(lienzo: pygame.Surface, tiempo: float) -> None:

    """UNA GOTITA DE SUDOR QUE RESBALA POR LA FRENTE DE CORALINE."""

    sprite = personajes.sprite_coraline_chica(True)
    x = POZO[0] - sprite.get_width() // 2 + 14
    y = boca().bottom - FILAS_CORALINE + 8 + int((tiempo * 6) % 8)

    pygame.draw.rect(lienzo, (190, 230, 250), (x, y, 2, 3))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    dibujar_pedacitos(lienzo, tiempo)
    dibujar_sudor(lienzo, tiempo)
    dibujar_manos(lienzo, int(math.sin(tiempo * 5) * 1.5 + 1))

    mostrar(ventana, lienzo)
