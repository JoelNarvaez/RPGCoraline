"""FONDO DIBUJADO CON CODIGO: LOS DEDOS TAMBORILEAN JUSTO JUNTO A LA BOLA DE NIEVE.

Muy de cerca, sobre la repisa de la chimenea (salon_otro.py): la bola de
nieve grande, con los papas de Coraline agitando las manitas, y a su lado
la mano de la otra madre que tamborilea sin darse cuenta de lo que tiene
junto. En un recuadro arriba, la cara de Coraline aparta la vista rapido,
con una gotita de nervios: que no lo note. Se usa en cap11_r08.

Lo que se mueve: los dedos, la nieve y los papas dentro de la bola, el
brillito que llama, la gotita y los ojos de Coraline que se van de lado.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, mostrar
from interfaz.fondos import personajes
from interfaz.fondos import salon_otro
from interfaz.fondos import salon_otro_ramas
from interfaz.fondos import detalles_ramas
from interfaz.fondos import partes_ramas

# LA REPISA SE VE MUY DE CERCA
CAMARA_X = 508
CAMARA_Y = 142
CAMARA_ANCHO = 100
ESCALA = 640 / CAMARA_ANCHO

BOLA = (int((salon_otro.BOLA[0] - CAMARA_X) * ESCALA), int((salon_otro.REPISA.y - 12 - CAMARA_Y) * ESCALA) + 4)
RADIO_BOLA = 58
MANO = (BOLA[0] + 92, 288)
HOMBRO = (ANCHO + 60, 250)

X_CORALINE = 300
CARA = pygame.Rect(X_CORALINE - 19, 300 - 92, 38, 36)      # el pedazo de Coraline que sale en el recuadro

CAPAS = {}


def crear_fondo() -> pygame.Surface:

    """LA REPISA DE CERCA, SIN LA BOLA (LA BOLA SE DIBUJA GRANDE ENCIMA)."""

    salon = salon_otro_ramas.salon("cerrada")
    return detalles_ramas.camara(salon, CAMARA_X, CAMARA_Y, CAMARA_ANCHO)


def crear_cara() -> pygame.Surface:

    """LA CARA DE CORALINE AGRANDADA, MIRANDO HACIA LA IZQUIERDA (APARTA LA VISTA)."""

    def dibujo(capa: pygame.Surface) -> None:
        personajes.dibujar_coraline_chica(capa, X_CORALINE, 300, False)

    return salon_otro_ramas.cara_de_cerca(dibujo, CARA, 3)


def dibujar_recuadro(lienzo: pygame.Surface, tiempo: float) -> None:

    """EL RECUADRO CON LA CARA DE CORALINE, SU GOTITA Y UNAS RAYITAS DE "NO MIRES"."""

    rect = salon_otro_ramas.recuadro(lienzo, CAPAS["cara"], 442, 18, (70, 30, 40))

    gota = (tiempo % 2.4) / 2.4
    if gota < 0.7:
        detalles_ramas.gotita(lienzo, rect.right - 22, rect.y + 16 + int(gota * 14))

    # RAYITAS DE PRISA: LOS OJOS SE FUERON DE LADO DE GOLPE
    for k in range(3):
        y = rect.y + 30 + k * 8
        pygame.draw.line(lienzo, (246, 236, 220), (rect.right - 10, y), (rect.right - 4 + int(math.sin(tiempo * 8 + k) * 2), y))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fondo" not in CAPAS:
        CAPAS["fondo"] = crear_fondo()
        CAPAS["cara"] = crear_cara()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fondo"].copy()

    late = (math.sin(tiempo * 1.6) + 1) / 2
    detalles_ramas.luz(lienzo, BOLA, RADIO_BOLA + 30, (220, 240, 255), 40 + int(late * 50))
    salon_otro.dibujar_bola_nieve(lienzo, BOLA, RADIO_BOLA, tiempo)

    # LA MANO TAMBORILEA A UN LADO DE LA BOLA (LOS DEDOS APUNTAN HACIA ELLA)
    salon_otro_ramas.mano_larga(lienzo, HOMBRO, MANO, tiempo, 0.25, True, 12)

    dibujar_recuadro(lienzo, tiempo)
    partes_ramas.orillas(lienzo)

    mostrar(ventana, lienzo)
