"""FONDO DIBUJADO CON CODIGO: EN EL ESPEJO YA SOLO ESTA ELLA.

El espejo de cerca de vaho_espejo.py. Coraline golpeo el vidrio con los
puños y ni siquiera tembló: en el reflejo ya no estan sus papas, solo ella,
despeinada y con los ojos rojos (la Coraline de personajes.py agrandada y
con tono frio). Sus nudillos quedaron rojos contra el vidrio y, desde el
piso, el gato la mira. Se usa en cap05_r04.

Lo que se mueve: los nudillos laten rojos, el reflejo respira y un brillo
cruza el vidrio.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, orillas_oscuras, mostrar
from interfaz.fondos import vaho_espejo
from interfaz.fondos import espejo_pasillo
from interfaz.fondos import personajes
from interfaz.fondos import detalles_ramas

VIDRIO = vaho_espejo.VIDRIO
FACTOR = 3                                     # el reflejo se agranda 3 veces
CABEZA = pygame.Rect(0, 0, 38, 62)             # la parte del sprite que se ve (cabeza y pecho)

CAPAS = {}


def crear_reflejo() -> pygame.Surface:

    """CORALINE DE personajes.py, VOLTEADA, AGRANDADA Y FRIA, CON PELOS PARADOS Y OJOS ROJOS."""

    sprite = personajes.sprite_coraline_chica(False).subsurface(CABEZA).copy()
    sprite = detalles_ramas.tenir(sprite, (140, 170, 220), 0.25)

    # DESPEINADA: MECHONES PARADOS ARRIBA DE LA CABEZA
    for x, alto in [(10, 4), (15, 6), (21, 5), (27, 3)]:
        for y in range(alto):
            sprite.set_at((x + (y % 2), 3 - y), (34, 42, 140, 255))

    grande = pygame.transform.scale(sprite, (CABEZA.width * FACTOR, CABEZA.height * FACTOR))

    # OJOS ROJOS: UN BORDE ROSADO ALREDEDOR DEL OJO QUE SE VE (MIRA A LA IZQUIERDA)
    pygame.draw.ellipse(grande, (230, 110, 120), (6 * FACTOR, 14 * FACTOR, 8 * FACTOR, 5 * FACTOR), 2)
    pygame.draw.line(grande, (230, 110, 120), (7 * FACTOR, 19 * FACTOR), (13 * FACTOR, 19 * FACTOR), 2)

    grande.set_alpha(215)
    return grande


def crear_fijo() -> pygame.Surface:

    lienzo = vaho_espejo.crear_vidrio_cerca()

    reflejo = crear_reflejo()
    lienzo.blit(reflejo, (VIDRIO.centerx - reflejo.get_width() // 2, VIDRIO.bottom - reflejo.get_height() + 6))

    # LA ORILLA DE ABAJO DEL MARCO VUELVE A TAPAR EL REFLEJO
    pygame.draw.rect(lienzo, espejo_pasillo.COLOR_MARCO, (vaho_espejo.MARCO.x, VIDRIO.bottom + 1,
                                                                       vaho_espejo.MARCO.width, vaho_espejo.MARCO.bottom - VIDRIO.bottom))

    orillas_oscuras(lienzo)

    return lienzo


def dibujar_puno(lienzo: pygame.Surface, tiempo: float) -> None:

    """EL PUÑO DE CORALINE CONTRA EL VIDRIO, CON LOS NUDILLOS ROJOS QUE LATEN."""

    x, y = VIDRIO.x + 22, VIDRIO.bottom - 64
    pygame.draw.rect(lienzo, detalles_ramas.COLOR_CONTORNO, (x - 30, y - 2, 34, 34))
    pygame.draw.rect(lienzo, (232, 190, 52), (x - 28, y, 30, 30))
    pygame.draw.rect(lienzo, detalles_ramas.COLOR_CONTORNO, (x - 2, y - 4, 30, 32), border_radius=8)
    pygame.draw.rect(lienzo, (236, 196, 168), (x, y - 2, 26, 28), border_radius=7)

    rojo = int(180 + math.sin(tiempo * 4) * 50)
    for i in range(4):
        pygame.draw.rect(lienzo, (rojo, 80, 80), (x + 20, y + 1 + i * 7, 5, 4))
        pygame.draw.line(lienzo, (204, 160, 140), (x + 4, y + 5 + i * 7), (x + 18, y + 5 + i * 7))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    vaho_espejo.destello(lienzo, tiempo)
    dibujar_puno(lienzo, tiempo)

    # EL GATO DESDE EL PISO, ASOMADO POR ABAJO A LA DERECHA
    personajes.dibujar_gato(lienzo, ANCHO - 30, ALTO + 70, False, tiempo, 2)

    mostrar(ventana, lienzo)
