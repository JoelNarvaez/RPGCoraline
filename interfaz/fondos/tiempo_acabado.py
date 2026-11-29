"""
FONDO DIBUJADO CON CODIGO: "EL TIEMPO SE ACABO". UNA SOLA OPORTUNIDAD.

EL SALON DE LA OTRA MADRE, MAS DE CERCA.
LA OTRA MADRE ESPERA CON LOS BRAZOS CRUZADOS
MIENTRAS GOLPEA EL PISO CON LA PUNTA DEL ZAPATO.

EN SU BURBUJA APARECE UN RELOJ DE ARENA VACIO
CON UNA X ROJA ENCIMA: EL TIEMPO SE TERMINO.

SE USA EN CAP11_R01.
"""

import math

import pygame

from interfaz.fondos.pintura import capa_vacia, pegar_con_contorno, mostrar
from interfaz.fondos import personajes
from interfaz.fondos import salon_otro
from interfaz.fondos import salon_otro_ramas
from interfaz.fondos import detalles_ramas
from interfaz.fondos import partes_ramas

Y_PISO = salon_otro.Y_PISO
X_MADRE = 548
X_CORALINE = 486

# EL PEDAZO DEL SALON QUE SE VE
CAMARA_X = 206
CAMARA_Y = 112
CAMARA_ANCHO = 400
ESCALA = 640 / CAMARA_ANCHO

BURBUJA = pygame.Rect(420, 40, 84, 50)

CAPAS = {}


def en_pantalla(punto: tuple) -> tuple:

    """DONDE QUEDA UN PUNTO DEL SALON DESPUES DE ACERCAR LA CAMARA."""

    return (
        int((punto[0] - CAMARA_X) * ESCALA),
        int((punto[1] - CAMARA_Y) * ESCALA)
    )


def crear_salon() -> pygame.Surface:

    """DIBUJA EL SALON CON LA OTRA MADRE."""

    lienzo = salon_otro_ramas.salon("cerrada")

    capa = capa_vacia()
    personajes.dibujar_otra_madre(capa, X_MADRE, "brazos_cruzados")
    pegar_con_contorno(lienzo, capa)

    return lienzo


def dibujar_burbuja(lienzo: pygame.Surface, tiempo: float) -> None:

    """EL RELOJ DE ARENA VACIO CON UNA X ROJA."""

    detalles_ramas.burbuja(
        lienzo,
        BURBUJA,
        (BURBUJA.right + 14, BURBUJA.bottom + 8)
    )

    # MOVIMIENTO DE LA BURBUJA
    tiembla = int(math.sin(tiempo * 20) * 1) if (tiempo % 1.5) < 0.3 else 0

    x = BURBUJA.x + 26 + tiembla
    y = BURBUJA.centery

    madera = (120, 80, 50)

    # PARTE SUPERIOR E INFERIOR DEL RELOJ
    pygame.draw.rect(
        lienzo,
        madera,
        (x - 11, y - 19, 22, 3)
    )

    pygame.draw.rect(
        lienzo,
        madera,
        (x - 11, y + 16, 22, 3)
    )

    # PARTE SUPERIOR DEL CRISTAL
    pygame.draw.polygon(
        lienzo,
        (210, 230, 240),
        [
            (x - 8, y - 16),
            (x + 8, y - 16),
            (x + 1, y),
            (x - 1, y)
        ]
    )

    # PARTE INFERIOR DEL CRISTAL
    pygame.draw.polygon(
        lienzo,
        (210, 230, 240),
        [
            (x - 1, y),
            (x + 1, y),
            (x + 8, y + 16),
            (x - 8, y + 16)
        ]
    )

    # TODA LA ARENA YA ESTA ABAJO
    pygame.draw.polygon(
        lienzo,
        (226, 180, 90),
        [
            (x - 7, y + 16),
            (x + 7, y + 16),
            (x, y + 6)
        ]
    )

    # CONTORNO DEL RELOJ
    pygame.draw.polygon(
        lienzo,
        detalles_ramas.COLOR_TINTA,
        [
            (x - 8, y - 16),
            (x + 8, y - 16),
            (x + 1, y),
            (x + 8, y + 16),
            (x - 8, y + 16),
            (x - 1, y)
        ],
        1
    )

    # TACHITA ROJA DENTRO DEL CRISTAL
    rojo = (190, 42, 52)

    # PRIMER TRAZO DE LA X
    pygame.draw.line(
        lienzo,
        rojo,
        (x - 5, y - 12),
        (x + 5, y + 12),
        2
    )

    # SEGUNDO TRAZO DE LA X
    pygame.draw.line(
        lienzo,
        rojo,
        (x + 5, y - 12),
        (x - 5, y + 12),
        2
    )

def dibujar_tap(lienzo: pygame.Surface, tiempo: float) -> None:

    """EL ZAPATO GOLPEA EL PISO Y APARECE UN TAP."""

    punta = en_pantalla((X_MADRE + 9, Y_PISO - 6))
    fase = (tiempo % 0.7) / 0.7

    if fase < 0.25:

        for dx, dy in [(-10, -4), (0, -10), (10, -4)]:

            pygame.draw.line(
                lienzo,
                (240, 226, 220),
                (punta[0] + dx // 2, punta[1] + dy // 2),
                (punta[0] + dx, punta[1] + dy),
                2
            )

    capa = pygame.Surface(
        (detalles_ramas.ancho_letras("TAP", 2) + 2, 12),
        pygame.SRCALPHA
    )

    detalles_ramas.letras(
        capa,
        "TAP",
        1,
        0,
        (240, 226, 220, 255),
        2
    )

    capa.set_alpha(int(255 * (1 - fase)))

    lienzo.blit(
        capa,
        (punta[0] - 70, punta[1] - 16 - int(fase * 12))
    )


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "salon" not in CAPAS:
        CAPAS["salon"] = crear_salon()

    tiempo = pygame.time.get_ticks() / 1000

    salon = CAPAS["salon"].copy()

    # FUEGO ANIMADO
    salon_otro.dibujar_fuego(salon, tiempo)

    # BOTONES DE LA OTRA MADRE
    personajes.dibujar_botones(
        salon,
        personajes.ojos_otra_madre(X_MADRE),
        tiempo,
        False,
        True
    )

    # CORALINE CON EL GATO
    salon_otro.dibujar_coraline_con_gato(
        salon,
        X_CORALINE,
        tiempo,
        True
    )

    # ACERCAMIENTO DE LA CAMARA
    lienzo = detalles_ramas.camara(
        salon,
        CAMARA_X,
        CAMARA_Y,
        CAMARA_ANCHO
    )

    # ZAPATO Y SONIDO DEL GOLPE
    dibujar_tap(lienzo, tiempo)

    # RELOJ DE ARENA TACHADO
    dibujar_burbuja(lienzo, tiempo)

    # BORDES DE LA ESCENA
    partes_ramas.orillas(lienzo)

    mostrar(ventana, lienzo)