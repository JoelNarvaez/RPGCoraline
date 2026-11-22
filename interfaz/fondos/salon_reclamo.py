"""FONDO DIBUJADO CON CODIGO: LA OTRA MADRE, MOLESTA, LA ESPERA EN EL SALON.

El salon de la otra madre (salon_otro.py) con la puerta pequena cerrada.
Coraline entra con el gato en brazos y las tres almas en el bolsillo. La otra
madre la espera de brazos cruzados, molesta: en su burbuja hay un bicho
tachado ("trajiste bichos"), le salen marcas de enojo y los botones le
brillan. El gato le bufa. Sobre la repisa, la bola de nieve brilla un
poquito. Se usa en cap11_n01 y en su rama cap11_r01.

Lo que se mueve: las llamas, las marcas de enojo, la burbuja que tiembla,
el bufido del gato, los botones y la bola de nieve.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO
from interfaz.fondos.pintura import COLOR_CONTORNO
from interfaz.fondos.pintura import capa_vacia, pegar_con_contorno, orillas_oscuras, mostrar
from interfaz.fondos import personajes
from interfaz.fondos import salon_otro

X_CORALINE = 452
X_MADRE = 516
BURBUJA = pygame.Rect(430, 112, 44, 30)

CAPAS = {}


def crear_fijo() -> pygame.Surface:

    lienzo = pygame.Surface((ANCHO, ALTO))
    salon_otro.dibujar_salon(lienzo, "cerrada")

    capa = capa_vacia()
    personajes.dibujar_otra_madre(capa, X_MADRE, "brazos_cruzados")
    pegar_con_contorno(lienzo, capa)

    orillas_oscuras(lienzo)

    return lienzo


def dibujar_enojo(lienzo: pygame.Surface, tiempo: float) -> None:

    """MARCAS DE ENOJO (COMO UNA CRUZ DE VENITAS) QUE LATEN JUNTO A LA CABEZA DE LA OTRA MADRE."""

    late = int((math.sin(tiempo * 6) + 1) * 1.5)
    x, y = X_MADRE + 24, 128
    color = (226, 40, 52)

    # CUATRO ESQUINITAS QUE SE ABREN Y SE CIERRAN, COMO UNA VENA HINCHADA
    for dx, dy in [(-1, -1), (1, -1), (-1, 1), (1, 1)]:
        esquina = (x + dx * 2, y + dy * 2)
        pygame.draw.lines(lienzo, color, False, [(esquina[0], esquina[1] + dy * (4 + late)), esquina,
                                                 (esquina[0] + dx * (4 + late), esquina[1])], 2)


def dibujar_burbuja(lienzo: pygame.Surface, tiempo: float) -> None:

    """BURBUJA CON UN BICHO TACHADO: "TRAJISTE BICHOS". TIEMBLA DE CORAJE."""

    tiembla = int(math.sin(tiempo * 30) * 1) if (tiempo % 2) < 0.4 else 0
    burbuja = BURBUJA.move(tiembla, 0)

    pygame.draw.ellipse(lienzo, COLOR_CONTORNO, burbuja.inflate(2, 2))
    pygame.draw.ellipse(lienzo, (246, 232, 236), burbuja)
    pygame.draw.polygon(lienzo, (246, 232, 236), [(burbuja.right - 8, burbuja.bottom - 5),
                                                  (burbuja.right - 2, burbuja.bottom - 8),
                                                  (X_MADRE - 14, 140)])

    # EL BICHO: UN GATITO NEGRO DIBUJADO MUY FEO
    cx, cy = burbuja.center
    pygame.draw.ellipse(lienzo, (30, 26, 34), (cx - 7, cy - 2, 14, 7))
    pygame.draw.circle(lienzo, (30, 26, 34), (cx + 6, cy - 3), 4)
    pygame.draw.polygon(lienzo, (30, 26, 34), [(cx + 3, cy - 5), (cx + 5, cy - 10), (cx + 7, cy - 6)])
    pygame.draw.polygon(lienzo, (30, 26, 34), [(cx + 7, cy - 5), (cx + 10, cy - 9), (cx + 10, cy - 4)])
    pygame.draw.line(lienzo, (30, 26, 34), (cx - 7, cy + 1), (cx - 12, cy - 4))

    # LA TACHA ROJA
    pygame.draw.line(lienzo, (210, 30, 44), (cx - 12, cy - 10), (cx + 12, cy + 8), 2)
    pygame.draw.line(lienzo, (210, 30, 44), (cx - 12, cy + 8), (cx + 12, cy - 10), 2)


def dibujar_bufido(lienzo: pygame.Surface, tiempo: float) -> None:

    """EL GATO LE BUFA A LA OTRA MADRE: RAYITAS QUE SALEN DE SU HOCICO DE VEZ EN CUANDO."""

    fase = tiempo % 2.5
    if fase > 0.8:
        return

    x, y = X_CORALINE + 16, salon_otro.Y_PISO - 52
    largo = 3 + int(fase * 8)
    for dy in [-4, 0, 4]:
        pygame.draw.line(lienzo, (236, 232, 240), (x + 4, y + dy // 2), (x + 4 + largo, y + dy))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    salon_otro.dibujar_fuego(lienzo, tiempo)
    salon_otro.dibujar_bola_en_repisa(lienzo, tiempo)
    personajes.dibujar_botones(lienzo, personajes.ojos_otra_madre(X_MADRE), tiempo, False, True)
    salon_otro.dibujar_coraline_con_gato(lienzo, X_CORALINE, tiempo)
    dibujar_bufido(lienzo, tiempo)
    dibujar_enojo(lienzo, tiempo)
    dibujar_burbuja(lienzo, tiempo)

    mostrar(ventana, lienzo)
