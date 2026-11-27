"""FONDO DIBUJADO CON CODIGO: LA COMPUTADORA DEL PAPA, CON UNA FRASE A MEDIAS.

Acercamiento al escritorio del estudio del papa, a oscuras. La computadora
sigue prendida: en la pantalla hay un documento a medio escribir y la ultima
linea dice "CORALINE, ¿YA VISTE DONDE..." y nada mas. El cursor parpadea.
La luz azul de la pantalla alumbra la taza de lapices, las hojas sueltas y,
en el vidrio, se refleja la silueta de Coraline. Se usa en cap04_r22.

Lo que se mueve: el cursor que parpadea, el brillo de la pantalla y la
lluvia en la ventana de atras.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, degradado, brillo, orillas_oscuras, mostrar
from interfaz.fondos import detalles_ramas

MONITOR = pygame.Rect(408, 70, 220, 176)
PANTALLA = pygame.Rect(426, 86, 184, 128)
Y_ESCRITORIO = 270
VENTANA = pygame.Rect(424, 6, 150, 54)
FRASE = "CORALINE, ¿YA VISTE DÓNDE..."

COLOR_PLASTICO = (214, 204, 180)
COLOR_PLASTICO_SOMBRA = (170, 160, 140)
COLOR_PANTALLA = (196, 214, 236)
COLOR_RENGLON = (120, 136, 160)

CAPAS = {}


def dibujar_cuarto(lienzo: pygame.Surface) -> None:

    """PARED VERDE OSCURA DEL ESTUDIO, UNA VENTANA CON LLUVIA ARRIBA Y EL ESCRITORIO DE MADERA."""

    degradado(lienzo, pygame.Rect(0, 0, ANCHO, Y_ESCRITORIO), (34, 44, 46), (48, 60, 58), 8)

    pygame.draw.rect(lienzo, (70, 56, 44), VENTANA.inflate(8, 8))
    degradado(lienzo, VENTANA, (40, 50, 76), (66, 76, 104), 4)
    pygame.draw.line(lienzo, (70, 56, 44), (VENTANA.centerx, VENTANA.y), (VENTANA.centerx, VENTANA.bottom), 3)

    # ESCRITORIO CON VETAS
    pygame.draw.rect(lienzo, (92, 62, 44), (0, Y_ESCRITORIO, ANCHO, ALTO - Y_ESCRITORIO))
    pygame.draw.rect(lienzo, (124, 86, 60), (0, Y_ESCRITORIO, ANCHO, 4))
    for i in range(12):
        y = Y_ESCRITORIO + 10 + (i * 11) % 80
        x = (i * 71) % ANCHO
        pygame.draw.line(lienzo, (80, 52, 38), (x, y), (x + 60, y))


def dibujar_monitor(capa: pygame.Surface) -> None:

    """MONITOR VIEJO DE PLASTICO BEIGE CON SU BASE Y EL TECLADO ENFRENTE."""

    pygame.draw.rect(capa, COLOR_PLASTICO_SOMBRA, (MONITOR.centerx - 30, MONITOR.bottom, 60, Y_ESCRITORIO - MONITOR.bottom))
    pygame.draw.rect(capa, COLOR_PLASTICO, (MONITOR.centerx - 50, Y_ESCRITORIO - 10, 100, 12), border_radius=3)
    pygame.draw.rect(capa, COLOR_PLASTICO, MONITOR, border_radius=8)
    pygame.draw.rect(capa, COLOR_PLASTICO_SOMBRA, (MONITOR.x, MONITOR.bottom - 18, MONITOR.width, 18),
                     border_bottom_left_radius=8, border_bottom_right_radius=8)
    pygame.draw.rect(capa, (40, 40, 46), PANTALLA.inflate(6, 6), border_radius=4)
    pygame.draw.circle(capa, (120, 200, 120), (MONITOR.right - 16, MONITOR.bottom - 9), 2)       # foquito verde

    # TECLADO
    pygame.draw.polygon(capa, COLOR_PLASTICO, [(424, 306), (614, 306), (626, 340), (412, 340)])
    for fila in range(3):
        for columna in range(14):
            x = 424 + columna * 14 - fila * 3
            pygame.draw.rect(capa, COLOR_PLASTICO_SOMBRA, (x, 312 + fila * 9, 11, 6))

    # TAZA CON LAPICES Y HOJAS SUELTAS
    pygame.draw.rect(capa, (70, 90, 120), (380, 236, 18, 34))
    for i, color in enumerate([(230, 180, 60), (200, 70, 70), (60, 120, 180)]):
        pygame.draw.line(capa, color, (384 + i * 5, 236), (382 + i * 6, 216 + i * 3), 2)
    pygame.draw.polygon(capa, (230, 226, 214), [(560, 276), (636, 270), (640, 300), (566, 304)])
    pygame.draw.polygon(capa, (240, 236, 226), [(574, 284), (630, 282), (632, 300), (578, 300)])


def dibujar_documento(lienzo: pygame.Surface) -> None:

    """EL DOCUMENTO: UNA BARRA DE ARRIBA, RENGLONES GRISES Y LA FRASE QUE QUEDO A MEDIAS."""

    degradado(lienzo, PANTALLA, COLOR_PANTALLA, (170, 190, 220), 6)
    pygame.draw.rect(lienzo, (70, 90, 150), (PANTALLA.x, PANTALLA.y, PANTALLA.width, 9))
    detalles_ramas.letras(lienzo, "DOCUMENTO", PANTALLA.x + 4, PANTALLA.y + 2, (230, 236, 250))

    pygame.draw.rect(lienzo, (250, 250, 252), (PANTALLA.x + 8, PANTALLA.y + 14, PANTALLA.width - 16, PANTALLA.height - 18))

    for i in range(9):
        largo = PANTALLA.width - 30 - (i * 23) % 50
        y = PANTALLA.y + 22 + i * 9
        pygame.draw.line(lienzo, COLOR_RENGLON, (PANTALLA.x + 14, y), (PANTALLA.x + 14 + largo, y), 2)

    detalles_ramas.letras(lienzo, FRASE, PANTALLA.x + 14, PANTALLA.y + 106, (40, 40, 60))


def crear_fijo() -> pygame.Surface:

    lienzo = pygame.Surface((ANCHO, ALTO))

    dibujar_cuarto(lienzo)
    detalles_ramas.contorno(lienzo, dibujar_monitor)
    dibujar_documento(lienzo)

    # EL REFLEJO DE CORALINE EN EL VIDRIO: UNA SILUETA MUY TENUE
    capa = pygame.Surface((ANCHO, ALTO), pygame.SRCALPHA)
    pygame.draw.ellipse(capa, (30, 40, 90, 40), (PANTALLA.right - 70, PANTALLA.y + 30, 40, 40))
    pygame.draw.rect(capa, (30, 40, 90, 40), (PANTALLA.right - 78, PANTALLA.y + 66, 56, 62), border_radius=12)
    lienzo.blit(capa, (0, 0))

    # LUZ AZUL DE LA PANTALLA SOBRE EL ESCRITORIO Y EL CUARTO A OSCURAS
    detalles_ramas.oscurecer(lienzo, (6, 8, 20, 60))
    brillo(lienzo, PANTALLA.center, 200, (150, 180, 255), 40)
    orillas_oscuras(lienzo)

    return lienzo


def dibujar_lluvia(lienzo: pygame.Surface, tiempo: float) -> None:

    """GOTITAS QUE RESBALAN POR EL VIDRIO DE LA VENTANA DE ATRAS."""

    for i in range(12):
        x = VENTANA.x + (i * 37) % VENTANA.width
        y = VENTANA.y + int((tiempo * 30 + i * 17) % VENTANA.height)
        pygame.draw.line(lienzo, (140, 160, 200), (x, y), (x, min(y + 3, VENTANA.bottom - 1)))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    dibujar_lluvia(lienzo, tiempo)

    # EL CURSOR PARPADEA JUSTO DESPUES DE LOS PUNTITOS
    if int(tiempo * 2) % 2 == 0:
        x = PANTALLA.x + 14 + detalles_ramas.ancho_letras(FRASE) + 2
        pygame.draw.rect(lienzo, (40, 40, 60), (x, PANTALLA.y + 105, 2, 7))

    fuerza = int(10 + math.sin(tiempo * 8) * 3)
    detalles_ramas.luz(lienzo, PANTALLA.center, 120, (200, 220, 255), fuerza)

    mostrar(ventana, lienzo)
