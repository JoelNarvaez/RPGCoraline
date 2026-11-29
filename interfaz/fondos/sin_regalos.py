
"""
FONDO DIBUJADO CON CODIGO: "NO HAY MAS REGALOS".
LOS DEDOS TAMBORILEAN SOBRE LA CHIMENEA.

ACERCAMIENTO A LA ESQUINA DE LA CHIMENEA DEL SALON
DE LA OTRA MADRE. EL BRAZO CRUZA LA PANTALLA Y
LA MANO SE APOYA SOBRE LA REPISA.

LOS DEDOS SON LARGOS Y DELGADOS. SE MUEVEN UNO
DETRAS DE OTRO, MOSTRANDO LA IMPACIENCIA DE LA
OTRA MADRE.

SE USA EN CAP11_R06.
"""

import math

import pygame

from interfaz.fondos.pintura import mostrar
from interfaz.fondos import salon_otro
from interfaz.fondos import salon_otro_ramas
from interfaz.fondos import detalles_ramas
from interfaz.fondos import partes_ramas


# EL PEDAZO DEL SALON QUE SE VE: LA CHIMENEA Y SU REPISA
CAMARA_X = 424
CAMARA_Y = 131
CAMARA_ANCHO = 150

ESCALA = 640 / CAMARA_ANCHO

# POSICIONES DEL BRAZO Y LA MANO
MANO = (566, 242)
HOMBRO = (280, 30)

# BURBUJA CON EL REGALO TACHADO
BURBUJA = pygame.Rect(440, 34, 78, 58)

CAPAS = {}


def dibujar_regalo(lienzo: pygame.Surface, centro: tuple) -> None:
    """DIBUJA UN REGALO CON UN MONO TACHADO."""

    x, y = centro

    # CAJA DEL REGALO
    pygame.draw.rect(
        lienzo,
        (150, 70, 110),
        (x - 13, y - 8, 26, 20)
    )

    # TAPA
    pygame.draw.rect(
        lienzo,
        (170, 86, 126),
        (x - 15, y - 12, 30, 6)
    )

    # LISTON
    pygame.draw.rect(
        lienzo,
        (240, 210, 120),
        (x - 2, y - 12, 4, 24)
    )

    # MONO
    pygame.draw.ellipse(
        lienzo,
        (240, 210, 120),
        (x - 10, y - 20, 10, 8),
        2
    )

    pygame.draw.ellipse(
        lienzo,
        (240, 210, 120),
        (x, y - 20, 10, 8),
        2
    )

    # BORDE DE LA CAJA
    pygame.draw.rect(
        lienzo,
        detalles_ramas.COLOR_TINTA,
        (x - 13, y - 8, 26, 20),
        1
    )

    # X ROJA QUE TACHА EL REGALO
    rojo = (210, 30, 44)

    pygame.draw.line(
        lienzo,
        rojo,
        (x - 20, y - 20),
        (x + 20, y + 16),
        3
    )

    pygame.draw.line(
        lienzo,
        rojo,
        (x - 20, y + 16),
        (x + 20, y - 20),
        3
    )


def dibujar_tac(lienzo: pygame.Surface, tiempo: float) -> None:
    """DIBUJA LAS RAYITAS DEL TAMBORILEO SOBRE LA MADERA."""

    # CADA DEDO TIENE UN MOMENTO DIFERENTE DE GOLPE
    for i in range(4):

        movimiento = math.sin(tiempo * 14 - i * 1.2)

        if movimiento > 0.3:
            continue

        x = MANO[0] + 24 + (i - 1.5) * 9
        y = MANO[1] + 6

        # PRIMERA RAYITA
        pygame.draw.line(
            lienzo,
            (246, 232, 220),
            (x - 4, y + 6),
            (x - 8, y + 10),
            2
        )

        # SEGUNDA RAYITA
        pygame.draw.line(
            lienzo,
            (246, 232, 220),
            (x + 2, y + 7),
            (x + 2, y + 12),
            2
        )


def dibujar_burbuja(lienzo: pygame.Surface, tiempo: float) -> None:
    """DIBUJA LA BURBUJA QUE TIEMBLA CON EL REGALO TACHADO."""

    # PEQUEÑO MOVIMIENTO DE LA BURBUJA
    tiembla = int(math.sin(tiempo * 30)) if (tiempo % 2) < 0.3 else 0

    burbuja = BURBUJA.move(tiembla, 0)

    # BURBUJA DE PENSAMIENTO
    detalles_ramas.burbuja(
        lienzo,
        burbuja,
        (burbuja.x - 30, burbuja.bottom + 4)
    )

    # REGALO EN SU INTERIOR
    dibujar_regalo(
        lienzo,
        (burbuja.centerx, burbuja.centery + 4)
    )


def dibujar(ventana: pygame.Surface) -> None:
    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    # CARGAR EL SALON UNA SOLA VEZ
    if "salon" not in CAPAS:
        CAPAS["salon"] = salon_otro_ramas.salon("cerrada")

    # TIEMPO PARA LAS ANIMACIONES
    tiempo = pygame.time.get_ticks() / 1000

    # COPIA DEL FONDO ORIGINAL
    salon = CAPAS["salon"].copy()

    # FUEGO ANIMADO DE LA CHIMENEA
    salon_otro.dibujar_fuego(salon, tiempo)

    # ACERCAMIENTO A LA REPISA
    lienzo = detalles_ramas.camara(
        salon,
        CAMARA_X,
        CAMARA_Y,
        CAMARA_ANCHO
    )

    # DIBUJAR LOS BORDES Y DETALLES DE LA ESCENA
    partes_ramas.orillas(lienzo)

    # BRAZO Y MANO LARGA DE LA OTRA MADRE
    salon_otro_ramas.mano_larga(
        lienzo,
        HOMBRO,
        MANO,
        tiempo,
        0.2,
        True,
        10
    )

    # MOVIMIENTO DE LOS DEDOS SOBRE LA REPISA
    dibujar_tac(lienzo, tiempo)

    # BURBUJA CON EL ULTIMO REGALO TACHADO
    dibujar_burbuja(lienzo, tiempo)

    # MOSTRAR LA ESCENA EN PANTALLA
    mostrar(ventana, lienzo)