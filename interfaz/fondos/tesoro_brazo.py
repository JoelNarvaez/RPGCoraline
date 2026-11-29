"""FONDO DIBUJADO CON CODIGO: "¿ADONDE VAS, TESORO?". LOS DEDOS LARGOS LA ALCANZAN.

El salon de la otra madre con la puerta abierta al pasillo oscuro
(puerta_pasillo.py), un poco mas de cerca. Coraline corrio hacia la puerta,
pero la otra madre estiro el brazo y la tomo de la muneca con sus dedos
larguisimos: Coraline queda inclinada hacia la puerta, jalada hacia atras.
En ese instante el gato salta solo de sus brazos, directo a la cara de la
otra madre, sin que nadie se lo pida. Se usa en cap11_r03.

Lo que se mueve (ciclo de 2.4 s): el gato que brinca en arco, el aire frio
que sale del pasillo, los botones, el fuego y Coraline que forcejea.
"""

import math

import pygame

from interfaz.fondos.pintura import capa_vacia, pegar_con_contorno, mostrar
from interfaz.fondos import personajes
from interfaz.fondos import salon_otro
from interfaz.fondos import salon_otro_ramas
from interfaz.fondos import puerta_pasillo
from interfaz.fondos import detalles_ramas
from interfaz.fondos import partes_ramas

Y_PISO = salon_otro.Y_PISO
X_MADRE = 556
X_CORALINE = 478

CAMARA_X = 128
CAMARA_Y = 64
CAMARA_ANCHO = 512
ESCALA = 640 / CAMARA_ANCHO

MUNECA = (X_CORALINE + 20, Y_PISO - 52)          # la muneca de Coraline, donde la agarran
CICLO = 2.4

CAPAS = {}


def crear_salon() -> pygame.Surface:

    lienzo = salon_otro_ramas.salon("pasillo")
    salon_otro.dibujar_bola_en_repisa(lienzo, 0)          # QUEDA DETRAS DE LA OTRA MADRE

    capa = capa_vacia()
    personajes.dibujar_otra_madre(capa, X_MADRE, "despedir")
    pegar_con_contorno(lienzo, capa)

    return lienzo


def dibujar_coraline(lienzo: pygame.Surface, tiempo: float) -> None:

    """CORALINE INCLINADA HACIA LA PUERTA, CON EL BRAZO JALADO HACIA ATRAS."""

    jalon = int(math.sin(tiempo * 16) * 1)
    sprite = personajes.sprite_coraline_chica(False)
    inclinada = pygame.transform.rotate(sprite, 10)
    detalles_ramas.dibujar_sprite(lienzo, inclinada, X_CORALINE + jalon, Y_PISO)

    capa = capa_vacia()
    hombro = (X_CORALINE + 6 + jalon, Y_PISO - 56)
    pygame.draw.line(capa, personajes.CORALINE_COLORES["B"], hombro, MUNECA, 5)
    pygame.draw.circle(capa, personajes.CORALINE_COLORES["E"], MUNECA, 3)
    pegar_con_contorno(lienzo, capa)


def dibujar_gato(lienzo: pygame.Surface, tiempo: float) -> None:

    """EL GATO BRINCA SOLO DESDE LOS BRAZOS DE CORALINE HACIA LA CARA DE LA OTRA MADRE."""

    fase = (tiempo % CICLO) / CICLO
    salto = min(1.0, fase / 0.7)
    inicio = (X_CORALINE - 6, Y_PISO - 46)
    fin = (X_MADRE - 10, 150)
    x = int(inicio[0] + (fin[0] - inicio[0]) * salto)
    y = int(inicio[1] + (fin[1] - inicio[1]) * salto - math.sin(salto * math.pi) * 40)

    if salto < 1:
        detalles_ramas.lineas_movimiento(lienzo, x - 30, y - 8, 18, False, (230, 226, 236))
    salon_otro_ramas.gato_volando(lienzo, (x, y), True, tiempo)


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "salon" not in CAPAS:
        CAPAS["salon"] = crear_salon()

    tiempo = pygame.time.get_ticks() / 1000

    salon = CAPAS["salon"].copy()
    salon_otro.dibujar_fuego(salon, tiempo)
    puerta_pasillo.dibujar_aire_frio(salon, tiempo)
    personajes.dibujar_botones(salon, personajes.ojos_otra_madre(X_MADRE), tiempo, False, True)

    dibujar_coraline(salon, tiempo)

    # EL BRAZO LARGUISIMO DE LA OTRA MADRE QUE LA TIENE AGARRADA DE LA MUNECA
    salon_otro_ramas.mano_larga(salon, personajes.hombro_saludo(X_MADRE, "madre"), (MUNECA[0] + 6, MUNECA[1] - 2),
                                tiempo, 0.6)
    dibujar_gato(salon, tiempo)

    lienzo = detalles_ramas.camara(salon, CAMARA_X, CAMARA_Y, CAMARA_ANCHO)

    partes_ramas.globo_con_letras(lienzo, (526, 34), "¿ADÓNDE VAS, TESORO?", (556, 72), False, escala=2)

    partes_ramas.orillas(lienzo)
    mostrar(ventana, lienzo)
