"""FONDO DIBUJADO CON CODIGO: LA PATADA. LA OTRA MADRE NI SE INMUTA, PERO AFLOJA LOS DEDOS.

Acercamiento a la parte de abajo del salon de la otra madre (puerta_pasillo.py):
el piso, el tapete, las piernas flacas de la otra madre y Coraline, que le
acaba de dar una patada en la espinilla con su bota amarilla (una estrellita
de golpe y el arco de la patada). Arriba, la mano de dedos largos que la
tenia agarrada se abre un instante... y el gato ya esta en el aire. Se usa
en cap11_r11.

Lo que se mueve: la estrellita del golpe, el arco de la patada, los dedos
que se abren y se cierran, el gato que pasa volando y el aire frio.
"""

import math

import pygame

from interfaz.fondos.pintura import capa_vacia, pegar_con_contorno, mostrar
from interfaz.fondos import personajes
from interfaz.fondos import salon_otro
from interfaz.fondos import salon_otro_ramas
from interfaz.fondos import puerta_pasillo
from interfaz.fondos import tesoro_brazo
from interfaz.fondos import detalles_ramas
from interfaz.fondos import partes_ramas

Y_PISO = salon_otro.Y_PISO
X_MADRE = 556
X_CORALINE = 506

CAMARA_X = 310
CAMARA_Y = 168
CAMARA_ANCHO = 260
ESCALA = 640 / CAMARA_ANCHO

ESPINILLA = (X_MADRE - 4, Y_PISO - 18)

CAPAS = {}


def en_pantalla(punto: tuple) -> tuple:

    return (int((punto[0] - CAMARA_X) * ESCALA), int((punto[1] - CAMARA_Y) * ESCALA))


def dibujar_coraline(lienzo: pygame.Surface) -> None:

    """CORALINE ECHADA HACIA ATRAS DESPUES DE PATEAR."""

    inclinada = pygame.transform.rotate(personajes.sprite_coraline_chica(True), 8)
    detalles_ramas.dibujar_sprite(lienzo, inclinada, X_CORALINE, Y_PISO)


def dibujar_golpe(lienzo: pygame.Surface, tiempo: float) -> None:

    """EL ARCO DE LA PATADA Y UNA ESTRELLITA EN LA ESPINILLA (YA EN LA PANTALLA ACERCADA)."""

    x, y = en_pantalla(ESPINILLA)
    fase = (tiempo % 1.6) / 1.6

    # ARCO DE LA PATADA, DE LA BOTA DE CORALINE A LA ESPINILLA
    bota = en_pantalla((X_CORALINE + 8, Y_PISO - 6))
    pygame.draw.arc(lienzo, (246, 236, 220), (bota[0] - 10, y - 30, x - bota[0] + 20, 60), 3.6, 5.6, 3)

    if fase < 0.5:
        tamano = 10 + int(fase * 16)
        puntos = []
        for k in range(10):
            radio = tamano if k % 2 == 0 else tamano // 2
            angulo = k / 10 * math.pi * 2 + 0.3
            puntos.append((x + int(math.cos(angulo) * radio), y + int(math.sin(angulo) * radio)))
        pygame.draw.polygon(lienzo, (250, 226, 110), puntos)
        pygame.draw.polygon(lienzo, (16, 12, 22), puntos, 2)


def dibujar_dedos(lienzo: pygame.Surface, tiempo: float) -> None:

    """LA MANO QUE AGARRABA A CORALINE SE ABRE UN INSTANTE Y LUEGO QUIERE VOLVER A CERRARSE."""

    abierta = 1.0 if (tiempo % 1.6) < 1.0 else 0.3
    mano = (584, 200)
    salon_otro_ramas.mano_larga(lienzo, (660, 0), mano, tiempo, abierta, False, 7)

    if abierta > 0.5:
        detalles_ramas.marca_sorpresa(lienzo, mano[0] + 4, mano[1] - 16)


def dibujar_gato(lienzo: pygame.Surface, tiempo: float) -> None:

    """EL GATO CRUZA ARRIBA, YA EN EL AIRE, CON LAS UNAS POR DELANTE."""

    fase = (tiempo % 1.6) / 1.6
    x = 440 + int(fase * 120)
    y = 40 - int(math.sin(fase * math.pi) * 16)
    detalles_ramas.lineas_movimiento(lienzo, x - 64, y - 14, 30, False, (236, 232, 240))
    salon_otro_ramas.gato_volando(lienzo, (x, y), True, tiempo, 2)


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "salon" not in CAPAS:
        CAPAS["salon"] = tesoro_brazo.crear_salon()

    tiempo = pygame.time.get_ticks() / 1000

    salon = CAPAS["salon"].copy()
    puerta_pasillo.dibujar_aire_frio(salon, tiempo)
    dibujar_coraline(salon)

    lienzo = detalles_ramas.camara(salon, CAMARA_X, CAMARA_Y, CAMARA_ANCHO)

    dibujar_golpe(lienzo, tiempo)
    dibujar_dedos(lienzo, tiempo)
    dibujar_gato(lienzo, tiempo)

    partes_ramas.orillas(lienzo)
    mostrar(ventana, lienzo)
