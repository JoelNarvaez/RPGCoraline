"""FONDO DIBUJADO CON CODIGO: EL GATO PASA COMO UN RAYO JUNTO A CORALINE.

El pasillo frio de aranazo_huida.py, pero ahora el gato ya no esta en la
cara de la otra madre: no necesita ayuda. Pasa corriendo por delante, muy
cerca de la pantalla, como una mancha negra con rayas de velocidad, rumbo a
la casa. Coraline corre detras apretando la bola de nieve y la llave negra
(que brilla en su mano). Al fondo, en la puerta, la otra madre grita con
una voz que ya no suena dulce: los zigzags del grito son mas grandes y
oscuros. Se usa en cap11_r04.

Lo que se mueve (el gato cruza cada 1.6 s): el gato y su estela, Coraline
corriendo con su vaho, la llave que destella, el grito y la escarcha.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, capa_vacia, pegar_con_contorno, mezclar, orillas_oscuras, mostrar
from interfaz.fondos import personajes
from interfaz.fondos import aranazo_huida
from interfaz.fondos import salon_otro_ramas
from interfaz.fondos import detalles_ramas

Y_PISO = aranazo_huida.Y_PISO
X_MADRE = aranazo_huida.X_MADRE
DESPLAZAMIENTO = 40                     # Coraline va un poco mas adelante que en aranazo_huida

CAPAS = {}


def crear_fijo() -> pygame.Surface:

    lienzo = pygame.Surface((ANCHO, ALTO))
    aranazo_huida.dibujar_pasillo(lienzo)
    aranazo_huida.dibujar_puerta(lienzo)

    capa = capa_vacia()
    personajes.dibujar_otra_madre(capa, X_MADRE, "brazos_abiertos")
    pegar_con_contorno(lienzo, capa)

    # LA VOZ YA NO ES DULCE: LA LUZ DE LA PUERTA SE VUELVE ROJIZA
    rojo = pygame.Surface(aranazo_huida.PUERTA.size, pygame.SRCALPHA)
    rojo.fill((200, 30, 50, 50))
    lienzo.blit(rojo, aranazo_huida.PUERTA.topleft)

    orillas_oscuras(lienzo)

    return lienzo


def dibujar_grito(lienzo: pygame.Surface, tiempo: float) -> None:

    """ZIGZAGS GRANDES Y OSCUROS QUE SALEN DE LA BOCA DE LA OTRA MADRE."""

    for k in range(4):
        fase = (tiempo * 1.5 + k / 4) % 1
        x = X_MADRE - 16 - int(fase * 130)
        y = 136 + (k % 2) * 14 - int(fase * 20)
        color = mezclar((240, 120, 130), aranazo_huida.COLOR_PARED, fase)
        puntos = [(x - i * 6, y + (5 if i % 2 else -5)) for i in range(7)]
        pygame.draw.lines(lienzo, color, False, puntos, 2)


def dibujar_llave(lienzo: pygame.Surface, tiempo: float) -> None:

    """LA LLAVE NEGRA EN LA OTRA MANO DE CORALINE, CON UN DESTELLO."""

    salto = abs(int(math.sin(tiempo * 9) * 4))
    x = aranazo_huida.X_CORALINE + DESPLAZAMIENTO + 6
    y = Y_PISO - 46 - salto
    pygame.draw.line(lienzo, (150, 140, 160), (x, y), (x + 9, y + 3), 4)
    pygame.draw.line(lienzo, (24, 20, 28), (x, y), (x + 9, y + 3), 2)
    pygame.draw.circle(lienzo, (24, 20, 28), (x, y), 2)
    if (tiempo % 1.2) < 0.2:
        detalles_ramas.luz(lienzo, (x + 8, y + 2), 8, (255, 240, 210), 160)


def dibujar_gato(lienzo: pygame.Surface, tiempo: float) -> None:

    """EL GATO PASA CORRIENDO MUY CERCA (GRANDE), DE DERECHA A IZQUIERDA, CON SU ESTELA."""

    fase = (tiempo % 1.6) / 1.6
    x = ANCHO + 80 - int(fase * (ANCHO + 240))
    y = Y_PISO + 18 - int(abs(math.sin(fase * math.pi * 4)) * 6)

    estela = pygame.Surface((ANCHO, ALTO), pygame.SRCALPHA)
    for k in range(6):
        largo = 40 + k * 12
        pygame.draw.line(estela, (220, 226, 240, 160 - k * 20), (x + 40, y - 18 + k * 6), (x + 40 + largo, y - 18 + k * 6), 2)
    lienzo.blit(estela, (0, 0))

    salon_otro_ramas.gato_volando(lienzo, (x, y), False, tiempo, 2)


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    dibujar_grito(lienzo, tiempo)
    detalles_ramas.desplazado(lienzo, lambda capa: aranazo_huida.dibujar_coraline(capa, tiempo), DESPLAZAMIENTO)
    dibujar_llave(lienzo, tiempo)
    dibujar_gato(lienzo, tiempo)

    mostrar(ventana, lienzo)
