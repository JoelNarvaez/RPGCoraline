"""FONDO DIBUJADO CON CODIGO: "ESAS SON MIAS". LOS BOTONES SE CLAVAN EN LA CANICA.

El salon de la otra madre (salon_otro.py), de cerca y con la luz enrojecida.
Coraline, con el gato en un brazo, levanta con la otra mano una de las
canicas (un alma) que brilla; el gato le bufa a la otra madre. La otra madre estira los
brazos sin darse cuenta y sus botones se clavan en la canica, hambrientos:
dos rayas punteadas van de sus ojos a la canica. Dice despacio "ESAS SON
MIAS". Se usa en cap11_r07.

Lo que se mueve: el brillo de la canica, las rayas punteadas que avanzan,
los botones, el gato que bufa, el fuego y el globo que tiembla.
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
X_MADRE = 540
X_CORALINE = 486

CAMARA_X = 214
CAMARA_Y = 112
CAMARA_ANCHO = 400
ESCALA = 640 / CAMARA_ANCHO

CANICA = (X_CORALINE + 30, Y_PISO - 60)          # en el salon, antes de acercar

CAPAS = {}


def en_pantalla(punto: tuple) -> tuple:

    return (int((punto[0] - CAMARA_X) * ESCALA), int((punto[1] - CAMARA_Y) * ESCALA))


def crear_salon() -> pygame.Surface:

    lienzo = salon_otro_ramas.salon("cerrada")

    # LA LUZ SE PONE ROJIZA: ALGO SE TENSA
    lienzo.fill((255, 200, 200), special_flags=pygame.BLEND_MULT)

    capa = capa_vacia()
    personajes.dibujar_otra_madre(capa, X_MADRE, "brazos_abiertos")
    pegar_con_contorno(lienzo, capa)

    # EL BRAZO DE CORALINE LEVANTADO CON LA CANICA (MANGA AMARILLA Y GUANTE)
    capa = capa_vacia()
    hombro = (X_CORALINE + 6, Y_PISO - 52)
    pygame.draw.line(capa, personajes.CORALINE_COLORES["B"], hombro, (CANICA[0] - 3, CANICA[1] + 6), 5)
    pygame.draw.circle(capa, personajes.CORALINE_COLORES["E"], (CANICA[0] - 2, CANICA[1] + 4), 3)
    CAPAS["brazo"] = capa

    return lienzo


def dibujar_miradas(lienzo: pygame.Surface, tiempo: float) -> None:

    """DOS RAYAS PUNTEADAS DE LOS BOTONES A LA CANICA: LOS PUNTITOS AVANZAN HACIA ELLA."""

    destino = en_pantalla(CANICA)
    for ojo in personajes.ojos_otra_madre(X_MADRE):
        inicio = en_pantalla(ojo)
        for k in range(10):
            avance = ((k / 10) + tiempo * 0.8) % 1
            x = int(inicio[0] + (destino[0] - inicio[0]) * avance)
            y = int(inicio[1] + (destino[1] - inicio[1]) * avance)
            pygame.draw.rect(lienzo, (40, 20, 26), (x - 2, y - 2, 5, 5))
            pygame.draw.rect(lienzo, (250, 110, 110), (x - 1, y - 1, 3, 3))


def dibujar_bufido(lienzo: pygame.Surface, tiempo: float) -> None:

    """RAYITAS QUE SALEN DEL HOCICO DEL GATO."""

    if tiempo % 2 > 0.9:
        return
    x, y = en_pantalla((X_CORALINE + 18, Y_PISO - 50))
    for dy in (-5, 0, 5):
        pygame.draw.line(lienzo, (240, 236, 240), (x, y + dy // 2), (x + 8 + int(tiempo % 2 * 8), y + dy), 2)


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "salon" not in CAPAS:
        CAPAS["salon"] = crear_salon()

    tiempo = pygame.time.get_ticks() / 1000

    salon = CAPAS["salon"].copy()
    salon_otro.dibujar_fuego(salon, tiempo)
    personajes.dibujar_botones(salon, personajes.ojos_otra_madre(X_MADRE), tiempo, False, True)
    salon_otro.dibujar_coraline_con_gato(salon, X_CORALINE, tiempo, True)
    pegar_con_contorno(salon, CAPAS["brazo"])

    lienzo = detalles_ramas.camara(salon, CAMARA_X, CAMARA_Y, CAMARA_ANCHO)

    dibujar_miradas(lienzo, tiempo)
    salon_otro_ramas.canica(lienzo, en_pantalla(CANICA), 0, tiempo)
    dibujar_bufido(lienzo, tiempo)

    tiembla = int(math.sin(tiempo * 24)) if (tiempo % 3) < 0.4 else 0
    partes_ramas.globo_con_letras(lienzo, (556 + tiembla, 26), "ESAS SON MÍAS", (590, 54), False, escala=2)

    partes_ramas.orillas(lienzo)
    mostrar(ventana, lienzo)
