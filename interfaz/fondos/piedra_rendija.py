"""FONDO DIBUJADO CON CODIGO: POR LA PIEDRA, LA MANO ES GRIS Y VIEJA. ATRAS, SOLO DOS BOTONES.

La puerta pequena del salon de verdad, de noche y muy de cerca
(manos_fantasma.py), con la rendija abierta y los dedos palidos de unas
rojas que se cuelan. Coraline pone la piedra con agujero frente a la
rendija: por el agujero todo se ve gris, como es de verdad (igual que en
vista_piedra.py). Ahi la mano no es blanca: es gris y vieja, seca como una
hoja, con venitas y orillas quebradas. Y atras, en lo oscuro del pasillo,
la otra madre ya no tiene cara: solo flotan dos botones. Se usa en
cap11_r17.

Lo que se mueve: los dedos que tantean (afuera blancos, adentro secos), los
dos botones que flotan y brillan en lo oscuro, y la piedra que tiembla un
poquito en la mano de Coraline.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, COLOR_CONTORNO, orillas_oscuras, mostrar
from interfaz.fondos import personajes
from interfaz.fondos import manos_fantasma
from interfaz.fondos import piedra
from interfaz.fondos import detalles_ramas

PUERTA = manos_fantasma.PUERTA
RENDIJA = 14

CAMARA_X = 316
CAMARA_Y = 181
CAMARA_ANCHO = 200
ESCALA = 640 / CAMARA_ANCHO

RADIO_AGUJERO = 58
BORDE = 20
CENTRO = (524, 160)

COLOR_VERDAD = (150, 150, 172)
HOJA = (128, 120, 104)
HOJA_OSCURA = (82, 76, 66)

CAPAS = {}


def en_pantalla(punto: tuple) -> tuple:

    return (int((punto[0] - CAMARA_X) * ESCALA), int((punto[1] - CAMARA_Y) * ESCALA))


def crear_capas() -> None:

    """LA PUERTA CON SU RENDIJA, VISTA NORMAL (DE NOCHE) Y VISTA POR LA PIEDRA (GRIS Y FRIA)."""

    salon = manos_fantasma.crear_fondo()
    manos_fantasma.dibujar_puerta(salon, RENDIJA)
    cerca = detalles_ramas.camara(salon, CAMARA_X, CAMARA_Y, CAMARA_ANCHO)

    afuera = cerca.copy()
    orillas_oscuras(afuera)
    CAPAS["afuera"] = afuera

    verdad = pygame.transform.grayscale(cerca)
    tinte = pygame.Surface((ANCHO, ALTO))
    tinte.fill(COLOR_VERDAD)
    verdad.blit(tinte, (0, 0), special_flags=pygame.BLEND_MULT)
    CAPAS["verdad"] = verdad

    mascara = pygame.Surface((RADIO_AGUJERO * 2, RADIO_AGUJERO * 2), pygame.SRCALPHA)
    pygame.draw.circle(mascara, (255, 255, 255, 255), (RADIO_AGUJERO, RADIO_AGUJERO), RADIO_AGUJERO)
    CAPAS["mascara"] = mascara


def puntas(tiempo: float) -> list:

    """DONDE EMPIEZA Y TERMINA CADA DEDO (YA EN LA PANTALLA ACERCADA)."""

    lista = []
    x0 = en_pantalla((PUERTA.x + RENDIJA, 0))[0]
    for k in range(5):
        y = en_pantalla((0, PUERTA.y + 16 + k * 12))[1]
        largo = 30 + int((math.sin(tiempo * 2.5 + k * 1.3) + 1) * 10)
        lista.append(((x0 - 20, y), (x0 + largo, y + int(math.sin(tiempo * 4 + k) * 4))))
    return lista


def dibujar_dedos_blancos(lienzo: pygame.Surface, tiempo: float) -> None:

    """COMO SE VEN SIN LA PIEDRA: BLANCOS COMO HUESO, CON UNAS ROJAS."""

    for inicio, punta in puntas(tiempo):
        pygame.draw.line(lienzo, COLOR_CONTORNO, inicio, punta, 9)
        pygame.draw.line(lienzo, personajes.MANO_HUESO, inicio, punta, 7)
        pygame.draw.line(lienzo, personajes.MANO_HUESO_SOMBRA, (inicio[0], inicio[1] + 2), (punta[0], punta[1] + 2), 2)
        pygame.draw.circle(lienzo, personajes.MANO_UNAS, punta, 4)


def dibujar_dedos_secos(lienzo: pygame.Surface, tiempo: float) -> None:

    """COMO ES DE VERDAD: GRISES Y VIEJOS, SECOS COMO HOJA, CON VENITAS Y LA ORILLA QUEBRADA."""

    for inicio, punta in puntas(tiempo):
        pygame.draw.line(lienzo, COLOR_CONTORNO, inicio, punta, 9)
        pygame.draw.line(lienzo, HOJA, inicio, punta, 7)
        pygame.draw.line(lienzo, HOJA_OSCURA, inicio, punta, 1)
        largo = punta[0] - inicio[0]
        for i in range(4, largo - 4, 7):
            x = inicio[0] + i
            y = inicio[1] + (punta[1] - inicio[1]) * i // max(largo, 1)
            pygame.draw.line(lienzo, HOJA_OSCURA, (x, y), (x + 3, y - 3))
            pygame.draw.line(lienzo, HOJA_OSCURA, (x, y), (x + 3, y + 3))
            if i % 3 == 0:
                lienzo.set_at((x + 1, y - 4), COLOR_CONTORNO)
        pygame.draw.polygon(lienzo, (96, 90, 80), [(punta[0] - 2, punta[1] - 3), (punta[0] + 5, punta[1]), (punta[0] - 2, punta[1] + 3)])


def dibujar_botones(lienzo: pygame.Surface, tiempo: float) -> None:

    """EN LO OSCURO DEL PASILLO, SIN CARA: SOLO DOS BOTONES QUE FLOTAN Y BRILLAN UN POCO."""

    x0 = en_pantalla((PUERTA.x, 0))[0]
    flota = int(math.sin(tiempo * 1.2) * 4)
    for dx in (0, 22):
        centro = (x0 + 10 + dx, 128 + flota)
        detalles_ramas.luz(lienzo, centro, 14, (200, 200, 220), 40)
        pygame.draw.circle(lienzo, (70, 70, 80), centro, 8)
        pygame.draw.circle(lienzo, (30, 30, 36), centro, 6)
        for ax, ay in [(-2, -2), (2, -2), (-2, 2), (2, 2)]:
            lienzo.set_at((centro[0] + ax, centro[1] + ay), (130, 130, 140))
        pygame.draw.line(lienzo, (160, 160, 170), (centro[0] - 2, centro[1] - 2), (centro[0] + 2, centro[1] + 2))
        pygame.draw.line(lienzo, (160, 160, 170), (centro[0] + 2, centro[1] - 2), (centro[0] - 2, centro[1] + 2))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "afuera" not in CAPAS:
        crear_capas()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["afuera"].copy()
    dibujar_dedos_blancos(lienzo, tiempo)

    # LO QUE SE VE POR EL AGUJERO
    tiembla = int(math.sin(tiempo * 3) * 2)
    centro = (CENTRO[0] + tiembla, CENTRO[1])
    verdad = CAPAS["verdad"].copy()
    dibujar_botones(verdad, tiempo)
    dibujar_dedos_secos(verdad, tiempo)

    caja = pygame.Rect(centro[0] - RADIO_AGUJERO, centro[1] - RADIO_AGUJERO, RADIO_AGUJERO * 2, RADIO_AGUJERO * 2)
    redondo = pygame.Surface(caja.size, pygame.SRCALPHA)
    redondo.blit(verdad, (0, 0), caja)
    redondo.blit(CAPAS["mascara"], (0, 0), special_flags=pygame.BLEND_RGBA_MULT)
    lienzo.blit(redondo, caja.topleft)

    piedra.dibujar_piedra(lienzo, centro[0], centro[1], RADIO_AGUJERO, BORDE, 0)

    mostrar(ventana, lienzo)
