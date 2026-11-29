"""FONDO DIBUJADO CON CODIGO: NINGUN LUGAR ES SEGURO PARA LA LLAVE.

El cuarto de Coraline de noche (valentia_gato.py), mas oscuro. Coraline, en
pijama, aprieta la llave contra el pecho. A su lado, tres vinetas como de
historieta con los escondites que probo: debajo del colchon, dentro de un
zapato y entre las hojas de un libro. En cada una, al rato aparece la punta
de unos dedos blancos con unas rojas asomandose por la orilla y una X roja
tacha el escondite: lo que la busca puede meterse en cualquier parte. Se
usa en cap12_r09.

Lo que se mueve (ciclo de 6 s): los dedos que se asoman en cada vineta, una
detras de otra, las X que aparecen y la gotita de Coraline.
"""

import math

import pygame

from interfaz.fondos.pintura import COLOR_CONTORNO, mezclar, mostrar
from interfaz.fondos import personajes
from interfaz.fondos import valentia_gato
from interfaz.fondos import casa_ramas
from interfaz.fondos import detalles_ramas
from interfaz.fondos import partes_ramas

Y_PISO = valentia_gato.Y_PISO
X_CORALINE = 468
VINETAS = [pygame.Rect(526, 18, 104, 58), pygame.Rect(526, 86, 104, 58), pygame.Rect(526, 154, 104, 58)]
CICLO = 6.0

CAPAS = {}


def dibujar_llave_chica(lienzo: pygame.Surface, x: int, y: int) -> None:

    negro = (22, 20, 26)
    pygame.draw.circle(lienzo, negro, (x - 7, y), 4, 2)
    pygame.draw.line(lienzo, negro, (x - 3, y), (x + 9, y), 2)
    pygame.draw.line(lienzo, negro, (x + 6, y), (x + 6, y + 4), 2)
    pygame.draw.line(lienzo, negro, (x + 9, y), (x + 9, y + 3), 2)


def dibujar_colchon(lienzo: pygame.Surface, rect: pygame.Rect) -> None:

    """EL COLCHON LEVANTADO DE UNA ORILLA, CON LA LLAVE ABAJO."""

    pygame.draw.rect(lienzo, (96, 70, 60), (rect.x + 6, rect.bottom - 16, rect.width - 12, 10))
    pygame.draw.polygon(lienzo, (210, 200, 190), [(rect.x + 8, rect.bottom - 18), (rect.right - 8, rect.bottom - 18),
                                                  (rect.right - 10, rect.y + 14), (rect.x + 30, rect.bottom - 26)])
    pygame.draw.polygon(lienzo, COLOR_CONTORNO, [(rect.x + 8, rect.bottom - 18), (rect.right - 8, rect.bottom - 18),
                                                 (rect.right - 10, rect.y + 14), (rect.x + 30, rect.bottom - 26)], 1)
    dibujar_llave_chica(lienzo, rect.centerx + 8, rect.bottom - 22)


def dibujar_zapato(lienzo: pygame.Surface, rect: pygame.Rect) -> None:

    """UN ZAPATO DE CORALINE CON LA LLAVE ASOMANDOSE ADENTRO."""

    x, y = rect.centerx, rect.bottom - 12
    dibujar_llave_chica(lienzo, x - 6, y - 16)
    pygame.draw.polygon(lienzo, (200, 60, 70), [(x - 26, y), (x + 24, y), (x + 24, y - 10), (x + 2, y - 12), (x - 20, y - 18)])
    pygame.draw.line(lienzo, (240, 236, 230), (x - 26, y), (x + 24, y), 2)
    pygame.draw.polygon(lienzo, COLOR_CONTORNO, [(x - 26, y), (x + 24, y), (x + 24, y - 10), (x + 2, y - 12), (x - 20, y - 18)], 1)


def dibujar_libro(lienzo: pygame.Surface, rect: pygame.Rect) -> None:

    """UN LIBRO ABIERTO CON LA LLAVE ENTRE LAS HOJAS."""

    x, y = rect.centerx, rect.centery + 6
    pygame.draw.polygon(lienzo, (90, 110, 150), [(x - 34, y - 12), (x, y - 6), (x + 34, y - 12), (x + 34, y + 12), (x, y + 16), (x - 34, y + 10)])
    pygame.draw.polygon(lienzo, (240, 234, 220), [(x - 31, y - 12), (x, y - 7), (x + 31, y - 12), (x + 31, y + 9), (x, y + 13), (x - 31, y + 7)])
    pygame.draw.line(lienzo, (190, 180, 170), (x, y - 7), (x, y + 13))
    for k in range(3):
        pygame.draw.line(lienzo, (190, 184, 176), (x - 26, y - 4 + k * 5), (x - 6, y - 1 + k * 5))
    dibujar_llave_chica(lienzo, x + 14, y)


def dibujar_dedos(lienzo: pygame.Surface, rect: pygame.Rect, asoma: float) -> None:

    """LA PUNTA DE CUATRO DEDOS BLANCOS QUE SE ASOMAN POR LA ORILLA DE ABAJO DE LA VINETA."""

    for i in range(4):
        x = rect.right - 34 + i * 7
        alto = int(asoma * (10 + i % 2 * 3))
        if alto <= 0:
            continue
        pygame.draw.rect(lienzo, personajes.MANO_HUESO, (x, rect.bottom - alto, 4, alto))
        pygame.draw.rect(lienzo, personajes.MANO_UNAS, (x, rect.bottom - alto, 4, 3))


def dibujar_vinetas(lienzo: pygame.Surface, tiempo: float) -> None:

    fase = tiempo % CICLO
    for i, (rect, dibujo) in enumerate(zip(VINETAS, [dibujar_colchon, dibujar_zapato, dibujar_libro])):
        pygame.draw.rect(lienzo, COLOR_CONTORNO, rect.inflate(6, 6))
        pygame.draw.rect(lienzo, (236, 226, 214), rect.inflate(4, 4))
        pygame.draw.rect(lienzo, (44, 50, 86), rect)
        dibujo(lienzo, rect)

        inicio = 0.6 + i * 1.6
        asoma = max(0.0, min(1.0, (fase - inicio) / 0.6))
        vieja = lienzo.get_clip()
        lienzo.set_clip(rect)
        dibujar_dedos(lienzo, rect, asoma)
        lienzo.set_clip(vieja)

        if fase > inicio + 0.8:
            rojo = (220, 40, 50)
            pygame.draw.line(lienzo, rojo, (rect.x + 30, rect.y + 8), (rect.right - 30, rect.bottom - 8), 4)
            pygame.draw.line(lienzo, rojo, (rect.x + 30, rect.bottom - 8), (rect.right - 30, rect.y + 8), 4)


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        lienzo = casa_ramas.cuarto_noche()
        lienzo.fill((170, 170, 200), special_flags=pygame.BLEND_MULT)
        detalles_ramas.dibujar_sprite(lienzo, detalles_ramas.sprite_pijama(True), X_CORALINE, Y_PISO)
        CAPAS["fijo"] = lienzo

    tiempo = pygame.time.get_ticks() / 1000
    lienzo = CAPAS["fijo"].copy()

    # LA LLAVE APRETADA CONTRA EL PECHO
    detalles_ramas.luz(lienzo, (X_CORALINE + 4, Y_PISO - 46), 12, (190, 200, 255), 70)
    dibujar_llave_chica(lienzo, X_CORALINE + 4, Y_PISO - 46)

    gota = (tiempo % 2.2) / 2.2
    if gota < 0.7:
        detalles_ramas.gotita(lienzo, X_CORALINE - 12, Y_PISO - 90 + int(gota * 6))

    dibujar_vinetas(lienzo, tiempo)

    partes_ramas.orillas(lienzo)
    mostrar(ventana, lienzo)
