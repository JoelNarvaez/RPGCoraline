"""FONDO DIBUJADO CON CODIGO: POR LA PIEDRA, SU MAMA DE VERDAD.

Desde los ojos de Coraline, como en vista_piedra.py, pero al reves de lo de
siempre: la sala de la tele al doble con la mama y su cafe. Afuera de la
piedra todo queda en sombra; por el agujero la mama se ve igual que siempre
(no gris ni fea): cansada, despeinada, con una mancha de cafe en la blusa, y
con una luz tibia alrededor. Su mama de verdad. Se usa en cap02_r27.

Lo que se mueve: la piedra va de la cara a la mancha de cafe y de regreso, el
vapor del cafe (adentro y afuera) y un corazoncito que sale cuando la piedra
esta en su cara.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, mostrar
from interfaz.fondos import personajes
from interfaz.fondos import detalles_ramas
from interfaz.fondos import partes_ramas
from interfaz.fondos import cocina_ramas
from interfaz.fondos import tele_ramas

ZONA = pygame.Rect(280, 120, ANCHO // 2, ALTO // 2)
X_MAMA = tele_ramas.X_MAMA
Y_PISO = tele_ramas.Y_PISO
TAZA = personajes.manos_mama(X_MAMA, Y_PISO + 10, False, 1)
MANCHA = (X_MAMA - 2, Y_PISO + 10 - 92)
RADIO = cocina_ramas.RADIO_AGUJERO

CAPAS = {}


def en_pantalla(x: float, y: float) -> tuple:

    return (int((x - ZONA.x) * 2), int((y - ZONA.y) * 2))


PUNTOS = [en_pantalla(X_MAMA - 4, Y_PISO + 10 - 128), en_pantalla(MANCHA[0], MANCHA[1]), en_pantalla(X_MAMA - 4, Y_PISO + 10 - 128)]


def crear_capas() -> None:

    sala = tele_ramas.crear_sala(True, 0)
    # LA MANCHA DE CAFE EN LA BLUSA
    pygame.draw.ellipse(sala, (150, 110, 70), (MANCHA[0] - 3, MANCHA[1] - 2, 6, 4))
    cerca = pygame.transform.scale(sala.subsurface(ZONA), (ANCHO, ALTO))

    # POR LA PIEDRA: LOS MISMOS COLORES, CON UNA LUZ TIBIA
    verdad = cerca.copy()
    detalles_ramas.luz(verdad, en_pantalla(X_MAMA, Y_PISO - 60), 160, (255, 210, 150), 60)
    CAPAS["verdad"] = verdad

    # AFUERA: EN LA SOMBRA DE LA PIEDRA
    afuera = cerca.copy()
    tinte = pygame.Surface((ANCHO, ALTO))
    tinte.fill((150, 140, 170))
    afuera.blit(tinte, (0, 0), special_flags=pygame.BLEND_MULT)
    partes_ramas.orillas(afuera)
    CAPAS["afuera"] = afuera

    mascara = pygame.Surface((RADIO * 2, RADIO * 2), pygame.SRCALPHA)
    pygame.draw.circle(mascara, (255, 255, 255, 255), (RADIO, RADIO), RADIO)
    CAPAS["mascara"] = mascara


def dibujar_vapor(lienzo: pygame.Surface, tiempo: float) -> None:

    """EL VAPOR DEL CAFE, AGRANDADO: SE DIBUJA EN CHICO Y SE PEGA AL DOBLE."""

    chico = pygame.Surface(ZONA.size, pygame.SRCALPHA)
    x, y = TAZA[0] - ZONA.x, TAZA[1] - ZONA.y
    for i in range(3):
        avance = (tiempo * 0.6 + i / 3) % 1
        vaiven = int(math.sin(tiempo * 3 + i * 2) * 2)
        chico.set_at((x - 2 + i * 2 + vaiven, y - 10 - int(avance * 22)), (220, 226, 226, int(255 * (1 - avance))))
    lienzo.blit(pygame.transform.scale(chico, (ANCHO, ALTO)), (0, 0))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "afuera" not in CAPAS:
        crear_capas()

    tiempo = pygame.time.get_ticks() / 1000
    centro = cocina_ramas.recorrido(PUNTOS, tiempo, 3)

    afuera = CAPAS["afuera"].copy()
    dibujar_vapor(afuera, tiempo)
    verdad = CAPAS["verdad"].copy()
    dibujar_vapor(verdad, tiempo)

    lienzo = cocina_ramas.pegar_vista({"afuera": afuera, "mascara": CAPAS["mascara"]}, centro, verdad)

    if int(tiempo / 3) % 3 != 1 and tiempo % 3 > 1:
        fase = (tiempo % 3 - 1) / 2
        capa = pygame.Surface((16, 14), pygame.SRCALPHA)
        detalles_ramas.corazon(capa, 0, 0, (240, 120, 150, int(240 * (1 - fase))), 2)
        lienzo.blit(capa, (centro[0] + 40, centro[1] - 40 - int(fase * 30)))

    mostrar(ventana, lienzo)
