"""FONDO DIBUJADO CON CODIGO: "CON JUEGOS, NO CON GRITOS".

La entrada de la otra casa (la de bienvenida_otra_madre.py), mas oscura.
Arriba de un ropero alto, casi invisible en la sombra, esta el gato: solo se
le ven los ojos azules, que van de un lado al otro (mueve la cabeza: no, asi
no). En su nube: un dado y unas cartas con una palomita verde, y un grito en
zigzag con una tache roja. Coraline lo mira desde abajo. Se usa en cap05_r20.

Lo que se mueve: los ojos del gato dicen que no, parpadean, y la nube cambia
de un dibujo al otro.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, capa_vacia, pegar_con_contorno, brillo, orillas_oscuras, mostrar
from interfaz.fondos import despedida_otros
from interfaz.fondos import bienvenida_otra_madre
from interfaz.fondos import personajes
from interfaz.fondos import detalles_ramas

Y_PISO = bienvenida_otra_madre.Y_PISO
ROPERO = pygame.Rect(560, 112, 66, Y_PISO - 112)
X_CORALINE = 500
NUBE = pygame.Rect(452, 30, 100, 58)

CAPAS = {}


def dibujar_ropero(capa: pygame.Surface) -> None:

    """ROPERO ALTO DE MADERA OSCURA CON DOS PUERTAS Y CORONA TALLADA."""

    pygame.draw.rect(capa, (70, 40, 46), ROPERO)
    pygame.draw.rect(capa, (90, 54, 60), (ROPERO.x - 4, ROPERO.y - 6, ROPERO.width + 8, 8))
    for x in (ROPERO.x + 4, ROPERO.centerx + 2):
        pygame.draw.rect(capa, (56, 32, 38), (x, ROPERO.y + 10, ROPERO.width // 2 - 6, ROPERO.height - 30), 2)
    pygame.draw.circle(capa, (200, 160, 90), (ROPERO.centerx - 4, ROPERO.centery), 2)
    pygame.draw.circle(capa, (200, 160, 90), (ROPERO.centerx + 4, ROPERO.centery), 2)


def crear_fijo() -> pygame.Surface:

    lienzo = pygame.Surface((ANCHO, ALTO))

    despedida_otros.dibujar_entrada(lienzo)
    bienvenida_otra_madre.dibujar_pasillo_oscuro(lienzo)

    capa = capa_vacia()
    dibujar_ropero(capa)
    pegar_con_contorno(lienzo, capa)

    personajes.dibujar_coraline_chica(lienzo, X_CORALINE, Y_PISO, True)

    # TODO SE OSCURECE; ARRIBA DEL ROPERO LA SOMBRA ES MAS NEGRA
    detalles_ramas.oscurecer(lienzo, (10, 6, 24, 130))
    sombra = pygame.Surface((ANCHO, ALTO), pygame.SRCALPHA)
    pygame.draw.ellipse(sombra, (0, 0, 0, 140), (ROPERO.x - 30, ROPERO.y - 70, ROPERO.width + 60, 90))
    lienzo.blit(sombra, (0, 0))

    # EL GATO: UNA SILUETA NEGRA SOBRE EL ROPERO (LOS OJOS VAN APARTE)
    silueta = pygame.mask.from_surface(personajes.sprite_gato(False), 127).to_surface(
        setcolor=(6, 4, 10, 255), unsetcolor=(0, 0, 0, 0))
    lienzo.blit(silueta, (ROPERO.centerx - silueta.get_width() // 2, ROPERO.y - 6 - silueta.get_height()))

    brillo(lienzo, (X_CORALINE, Y_PISO - 60), 60, (200, 170, 220), 20)
    detalles_ramas.nube(lienzo, NUBE, (ROPERO.centerx - 20, ROPERO.y - 60))

    orillas_oscuras(lienzo)

    return lienzo


def dibujar_ojos(lienzo: pygame.Surface, tiempo: float) -> None:

    """DOS OJOS AZULES QUE VAN DE UN LADO AL OTRO (EL GATO DICE QUE NO) Y PARPADEAN."""

    lado = int(math.sin(tiempo * 5) * 4) if (tiempo % 4) < 2 else 0
    x = ROPERO.centerx - 6 + lado
    y = ROPERO.y - 50

    if tiempo % 4 > 3.8:
        pygame.draw.line(lienzo, (60, 90, 130), (x - 6, y), (x + 2, y))
        pygame.draw.line(lienzo, (60, 90, 130), (x + 8, y), (x + 16, y))
        return

    for dx in (-2, 12):
        detalles_ramas.luz(lienzo, (x + dx, y), 8, (120, 190, 255), 50)
        pygame.draw.ellipse(lienzo, (110, 180, 240), (x + dx - 4, y - 2, 8, 5))
        pygame.draw.rect(lienzo, (10, 10, 20), (x + dx - 1, y - 2, 2, 5))


def dibujar_consejo(lienzo: pygame.Surface, tiempo: float) -> None:

    """EN LA NUBE: JUEGOS CON PALOMITA (2.5 s) Y UN GRITO CON TACHE (2.5 s)."""

    cx, cy = NUBE.centerx, NUBE.centery

    if tiempo % 5 < 2.5:
        pygame.draw.rect(lienzo, (250, 250, 250), (cx - 22, cy - 9, 16, 16), border_radius=3)
        pygame.draw.rect(lienzo, detalles_ramas.COLOR_TINTA, (cx - 22, cy - 9, 16, 16), 1, border_radius=3)
        for dx, dy in [(4, 4), (11, 11), (8, 8)]:
            pygame.draw.rect(lienzo, detalles_ramas.COLOR_TINTA, (cx - 22 + dx - 1, cy - 9 + dy - 1, 2, 2))
        pygame.draw.rect(lienzo, (240, 236, 220), (cx - 2, cy - 12, 12, 18))
        pygame.draw.rect(lienzo, (200, 40, 50), (cx + 1, cy - 9, 4, 4))
        pygame.draw.lines(lienzo, (60, 170, 90), False, [(cx + 16, cy), (cx + 20, cy + 5), (cx + 28, cy - 7)], 3)
    else:
        puntos = [(cx - 24 + i * 6, cy - 6 + (i % 2) * 10) for i in range(7)]
        pygame.draw.lines(lienzo, (200, 60, 70), False, puntos, 2)
        pygame.draw.line(lienzo, (210, 30, 40), (cx + 18, cy - 8), (cx + 30, cy + 6), 3)
        pygame.draw.line(lienzo, (210, 30, 40), (cx + 30, cy - 8), (cx + 18, cy + 6), 3)


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    dibujar_ojos(lienzo, tiempo)
    dibujar_consejo(lienzo, tiempo)

    mostrar(ventana, lienzo)
