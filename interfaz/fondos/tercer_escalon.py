"""FONDO DIBUJADO CON CODIGO: CORALINE SE TROPIEZA EN EL TERCER ESCALON.

El sotano de sotano.py. Coraline quiso subir corriendo y se cayo sentada en
el tercer escalon. El ruido la delata: el monton de cortinas se mueve y algo
blanco y blando se levanta despacio (lo que queda del otro padre), pero no
se lanza contra ella: solo la mira con sus dos botones. Se usa en cap09_r03.

Lo que se mueve (ciclo de 8 s): la masa se levanta de entre las cortinas y
se queda mirando; el "¡PUM!" del tropezon al principio, el foco que se
mece, las moscas y la gota.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, capa_vacia, pegar_con_contorno, mostrar
from interfaz.fondos import sotano
from interfaz.fondos import detalles_ramas
from interfaz.fondos import partes_ramas

Y_PISO = sotano.Y_PISO
ESCALON = sotano.punto_escalera(3 / sotano.ESCALONES)
X_MASA = sotano.X_CORTINAS + 8

CAPAS = {}


def crear_fijo() -> pygame.Surface:

    lienzo = pygame.Surface((ANCHO, ALTO))
    sotano.dibujar_sotano(lienzo)
    partes_ramas.coraline_sentada(lienzo, ESCALON[0] + 6, ESCALON[1], False, False)
    partes_ramas.orillas(lienzo)

    return lienzo


def alto_masa(tiempo: float) -> int:

    """LA MASA SE LEVANTA DE 20 (ECHADA) A 70 EN 3 SEGUNDOS Y SE QUEDA ASI."""

    fase = tiempo % 8

    if fase < 1:
        return 20
    if fase < 4:
        return 20 + int((fase - 1) / 3 * 50)

    return 70


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000
    fase = tiempo % 8

    lienzo = CAPAS["fijo"].copy()

    sotano.dibujar_foco(lienzo, tiempo)
    sotano.dibujar_padre_derretido(lienzo, X_MASA, Y_PISO, tiempo, alto_masa(tiempo), False, 2)

    # LAS CORTINAS QUE SE LE RESBALAN ENCIMA MIENTRAS SE LEVANTA
    capa = capa_vacia()
    sotano.dibujar_cortinas(capa, 1 if math.sin(tiempo * 3) > 0 else 0)
    pegar_con_contorno(lienzo, capa)

    sotano.dibujar_moscas(lienzo, tiempo)
    sotano.dibujar_gota(lienzo, tiempo)

    if fase < 1:
        detalles_ramas.marca_sorpresa(lienzo, ESCALON[0] + 4, ESCALON[1] - 70)
        detalles_ramas.lineas_movimiento(lienzo, ESCALON[0] + 30, ESCALON[1] - 40, 20, False, (220, 210, 200))
    else:
        detalles_ramas.gotita(lienzo, ESCALON[0] - 2, ESCALON[1] - 66)

    mostrar(ventana, lienzo)
