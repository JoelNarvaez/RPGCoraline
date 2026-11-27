"""FONDO DIBUJADO CON CODIGO: EL JARDIN DE LA OTRA CASA, COMO RECIEN PINTADO.

Coraline ignora al gato y sigue de largo. Es la misma casa de exterior_gato,
pero mas brillante: colores mas vivos, brillitos de pintura fresca en la
fachada y el pasto. Coraline camina hacia la izquierda sin voltear y el gato
la sigue de lejos, brincando por el muro. Se usa en cap04_r01.

Lo que se mueve: Coraline camina en su lugar (rebota), el gato brinca de un
lado del muro al otro, los brillitos de pintura y los focos de la marquesina.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, brillo, mostrar
from interfaz.fondos import exterior_gato
from interfaz.fondos import personajes
from interfaz.fondos import detalles_ramas

Y_PISO = 300
X_CORALINE = 436
Y_MURO = 278
LADOS_GATO = (612, 520)          # el gato brinca entre estos dos lugares del muro
BRILLITOS = [(470, 120), (520, 210), (590, 236), (446, 240), (612, 190), (500, 96), (560, 128), (430, 312),
             (488, 330), (604, 330), (540, 318)]

CAPAS = {}


def crear_fijo() -> pygame.Surface:

    """LA CASA DE exterior_gato, CON LOS COLORES SUBIDOS COMO PINTURA FRESCA."""

    lienzo = exterior_gato.crear_fijo().copy()

    # TODO MAS BRILLANTE: SE LE SUMA LUZ Y SE MULTIPLICA UN POCO HACIA EL ROSA
    lienzo.fill((26, 18, 22), special_flags=pygame.BLEND_ADD)
    lienzo.fill((255, 236, 246), special_flags=pygame.BLEND_MULT)

    # REFLEJOS LARGOS DE PINTURA FRESCA EN LA PARED DE LA CASA
    capa = pygame.Surface((ANCHO, ALTO), pygame.SRCALPHA)
    for x in range(420, 640, 46):
        pygame.draw.line(capa, (255, 255, 255, 40), (x, 186), (x + 16, 170), 3)
        pygame.draw.line(capa, (255, 255, 255, 26), (x + 6, 220), (x + 20, 206), 2)
    lienzo.blit(capa, (0, 0))

    brillo(lienzo, (520, 220), 150, (255, 220, 230), 30)

    return lienzo


def dibujar_brillitos(lienzo: pygame.Surface, tiempo: float) -> None:

    """DESTELLOS EN CRUZ QUE PRENDEN Y APAGAN, COMO PINTURA QUE TODAVIA NO SE SECA."""

    for i, (x, y) in enumerate(BRILLITOS):

        fuerza = math.sin(tiempo * 2.4 + i * 1.7)

        if fuerza < 0.3:
            continue

        largo = 2 if fuerza < 0.75 else 3
        pygame.draw.line(lienzo, (255, 250, 240), (x - largo, y), (x + largo, y))
        pygame.draw.line(lienzo, (255, 250, 240), (x, y - largo), (x, y + largo))


def dibujar_gato(lienzo: pygame.Surface, tiempo: float) -> None:

    """EL GATO SE QUEDA SENTADO UN RATO Y LUEGO BRINCA AL OTRO LADO DEL MURO."""

    ciclo = tiempo % 8
    ida = int(tiempo // 8) % 2 == 0
    desde, hasta = LADOS_GATO if ida else LADOS_GATO[::-1]

    if ciclo < 6.8:
        personajes.dibujar_gato(lienzo, desde, Y_MURO, False, tiempo)
        return

    # EL BRINCO: UN ARCO DE 1.2 SEGUNDOS
    avance = (ciclo - 6.8) / 1.2
    x = int(desde + (hasta - desde) * avance)
    y = Y_MURO - int(math.sin(avance * math.pi) * 34)

    personajes.dibujar_gato(lienzo, x, y, hasta > desde, tiempo)


def dibujar_coraline(lienzo: pygame.Surface, tiempo: float) -> None:

    """CORALINE CAMINA HACIA LA IZQUIERDA (SIGUE DE LARGO) CON UN REBOTE SUAVE Y POLVITO."""

    rebote = int(abs(math.sin(tiempo * 5)) * 2)
    personajes.dibujar_coraline_chica(lienzo, X_CORALINE, Y_PISO - rebote, False)

    paso = (tiempo * 2.5) % 1
    pygame.draw.circle(lienzo, (200, 190, 170), (X_CORALINE + 14 + int(paso * 8), Y_PISO - 2), 2 - int(paso * 2))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    exterior_gato.dibujar_luces(lienzo, tiempo)
    dibujar_brillitos(lienzo, tiempo)
    dibujar_gato(lienzo, tiempo)
    dibujar_coraline(lienzo, tiempo)

    detalles_ramas.lineas_movimiento(lienzo, X_CORALINE + 24, Y_PISO - 70, 40, False, (250, 236, 240))

    mostrar(ventana, lienzo)
