"""FONDO DIBUJADO CON CODIGO: POR LA PIEDRA, LOS FANTASMAS SE VEN COMO NINOS DE VERDAD.

Desde los ojos de Coraline, como en vista_piedra.py: el hueco detras del
espejo al doble, con los tres fantasmas palidos. Coraline pasa la piedra con
agujero de uno a otro y, por el agujero, cada uno se ve como era: un nino
vivo, con ropa de color, cara de piel y cachetes rosas, mirandola con
esperanza (partes_ramas.nino_de_verdad). Se usa en cap07_r17.

Lo que se mueve: la piedra va de un fantasma a otro (3 s cada uno) con un
temblorcito; los fantasmas flotan y, por la piedra, el nino tiene una luz
tibia alrededor.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO
from interfaz.fondos.pintura import mostrar
from interfaz.fondos import hueco_espejo
from interfaz.fondos import detalles_ramas
from interfaz.fondos import partes_ramas
from interfaz.fondos import piedra
from interfaz.fondos import vista_piedra

ZONA = pygame.Rect(320, 96, ANCHO // 2, ALTO // 2)        # el pedazo del hueco que se agranda x2
FANTASMAS = [("capa", 522, 196), ("cofia", 564, 204), ("pequeno", 604, 196)]
RADIO_AGUJERO = 34
BORDE = 20

CAPAS = {}


def en_pantalla(x: float, y: float) -> tuple:

    """DE UN PUNTO DEL HUECO A DONDE QUEDA YA AGRANDADO."""

    return (int((x - ZONA.x) * 2), int((y - ZONA.y) * 2))


def crear_capas() -> None:

    """LA VISTA NORMAL (FANTASMAS PALIDOS) Y LA DE VERDAD (NINOS VIVOS), LAS DOS YA AGRANDADAS."""

    for cual in ("afuera", "verdad"):

        hueco = pygame.Surface((ANCHO, ALTO))
        hueco_espejo.dibujar_hueco(hueco, 0.35)

        for quien, x, y in FANTASMAS:
            if cual == "afuera":
                detalles_ramas.luz(hueco, (x, y + 34), 40, (190, 206, 246), 34)
                sprite = hueco_espejo.sprite_fantasma(quien).copy()
                sprite.set_alpha(150)
            else:
                detalles_ramas.luz(hueco, (x, y + 30), 40, (255, 220, 170), 50)
                sprite = partes_ramas.nino_de_verdad(quien)
            hueco.blit(sprite, (x - sprite.get_width() // 2, y))

        cerca = pygame.transform.scale(hueco.subsurface(ZONA), (ANCHO, ALTO))

        if cual == "afuera":
            # LO DE AFUERA DE LA PIEDRA, EN SU SOMBRA
            tinte = pygame.Surface((ANCHO, ALTO))
            tinte.fill((170, 170, 200))
            cerca.blit(tinte, (0, 0), special_flags=pygame.BLEND_MULT)
            partes_ramas.orillas(cerca)

        CAPAS[cual] = cerca

    mascara = pygame.Surface((RADIO_AGUJERO * 2, RADIO_AGUJERO * 2), pygame.SRCALPHA)
    pygame.draw.circle(mascara, (255, 255, 255, 255), (RADIO_AGUJERO, RADIO_AGUJERO), RADIO_AGUJERO)
    CAPAS["mascara"] = mascara


def centro_de_la_piedra(tiempo: float) -> tuple:

    """LA PIEDRA SE QUEDA EN LA CARA DE CADA FANTASMA Y SE PASA AL SIGUIENTE (3 s CADA UNO)."""

    caras = []
    for quien, x, y in FANTASMAS:
        caras.append(en_pantalla(x, y + (40 if quien == "pequeno" else 18)))

    turno = int(tiempo / 3) % len(caras)
    fase = (tiempo % 3) / 3
    antes = caras[turno - 1]
    ahora = caras[turno]

    # LOS PRIMEROS 0.6 s SE MUEVE (SUAVE), LUEGO SE QUEDA
    avance = min(1.0, fase / 0.2)
    avance = (1 - math.cos(avance * math.pi)) / 2

    x = antes[0] + (ahora[0] - antes[0]) * avance + math.sin(tiempo * 3) * 1.5
    y = antes[1] + (ahora[1] - antes[1]) * avance + math.cos(tiempo * 2.3) * 1.5

    return (int(x), int(y))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "afuera" not in CAPAS:
        crear_capas()

    tiempo = pygame.time.get_ticks() / 1000
    centro = centro_de_la_piedra(tiempo)
    flota = int(math.sin(tiempo * 1.4) * 4)

    lienzo = CAPAS["afuera"].copy()
    verdad = CAPAS["verdad"]

    # TODO EL HUECO FLOTA UN POQUITO JUNTO CON LOS FANTASMAS (SE MUEVE LO QUE SE VE, NO LA PIEDRA)
    lienzo.scroll(0, flota)

    vista = pygame.Surface((RADIO_AGUJERO * 2, RADIO_AGUJERO * 2), pygame.SRCALPHA)
    vista.blit(verdad, (RADIO_AGUJERO - centro[0], RADIO_AGUJERO - centro[1] + flota))
    vista.blit(CAPAS["mascara"], (0, 0), special_flags=pygame.BLEND_RGBA_MULT)
    lienzo.blit(vista, (centro[0] - RADIO_AGUJERO, centro[1] - RADIO_AGUJERO))

    piedra.dibujar_piedra(lienzo, centro[0], centro[1], RADIO_AGUJERO, BORDE, 0)
    vista_piedra.dibujar_mano(lienzo, centro)

    mostrar(ventana, lienzo)
