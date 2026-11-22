"""FONDO DIBUJADO CON CODIGO: LA BOLA DE NIEVE SOBRE LA CHIMENEA.

Mas de cerca que en salon_reclamo: la chimenea del salon de la otra madre
(salon_otro.py) se ve grande y, en la repisa, la bola de nieve con dos
figuritas adentro que agitan las manos: son los papas de Coraline. Coraline
le da la espalda a proposito y mira la puerta pequena, que en este mundo da a
una pared de ladrillos. Desde la bola salen unos destellos que la llaman,
pero ella no voltea. Se usa con "espejo" (la chimenea queda a la izquierda)
en cap11_n02 y en su rama cap11_r02.

Lo que se mueve: la nieve dentro de la bola, los papas que agitan las manos,
los destellos, las llamas y una gota de sudor nervioso en Coraline.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO
from interfaz.fondos.pintura import COLOR_CONTORNO
from interfaz.fondos.pintura import mezclar, brillo, orillas_oscuras, mostrar
from interfaz.fondos import personajes
from interfaz.fondos import salon_otro

Y_PISO = salon_otro.Y_PISO
X_CORALINE = 430
PUERTA = pygame.Rect(318, 226, 46, Y_PISO - 226)

CHIMENEA = pygame.Rect(476, 150, 164, Y_PISO - 150)
HOGAR = pygame.Rect(510, 206, 100, Y_PISO - 206)
REPISA = pygame.Rect(462, 140, 178, 12)
BOLA = (560, 106)
RADIO_BOLA = 24

CAPAS = {}


def dibujar_chimenea_grande(lienzo: pygame.Surface) -> None:

    """LA MISMA CHIMENEA DE PIEDRA, MAS DE CERCA, CON SU REPISA DE MADERA."""

    piedra = salon_otro.COLOR_PIEDRA
    pygame.draw.rect(lienzo, piedra, CHIMENEA)
    for fila, y in enumerate(range(CHIMENEA.y, CHIMENEA.bottom, 14)):
        pygame.draw.line(lienzo, mezclar(piedra, (0, 0, 0), 0.3), (CHIMENEA.x, y), (CHIMENEA.right, y))
        for x in range(CHIMENEA.x + (fila % 2) * 14, CHIMENEA.right, 28):
            pygame.draw.line(lienzo, mezclar(piedra, (0, 0, 0), 0.3), (x, y), (x, y + 14))
            pygame.draw.line(lienzo, mezclar(piedra, (255, 255, 255), 0.2), (x + 1, y + 1), (x + 10, y + 1))
    pygame.draw.rect(lienzo, COLOR_CONTORNO, CHIMENEA, 1)

    pygame.draw.rect(lienzo, (14, 8, 10), HOGAR, border_top_left_radius=34, border_top_right_radius=34)
    pygame.draw.rect(lienzo, (60, 50, 48), (HOGAR.x - 6, HOGAR.bottom - 6, HOGAR.width + 12, 6))

    pygame.draw.rect(lienzo, salon_otro.COLOR_MADERA, REPISA)
    pygame.draw.line(lienzo, salon_otro.COLOR_MADERA_CLARA, REPISA.topleft, REPISA.topright, 2)
    pygame.draw.rect(lienzo, COLOR_CONTORNO, REPISA, 1)

    # UN RELOJ Y UN CANDELERO EN LA REPISA
    pygame.draw.rect(lienzo, (120, 80, 50), (604, REPISA.y - 26, 22, 26), border_top_left_radius=8,
                     border_top_right_radius=8)
    pygame.draw.circle(lienzo, (230, 220, 200), (615, REPISA.y - 15), 7)
    pygame.draw.line(lienzo, COLOR_CONTORNO, (615, REPISA.y - 15), (615, REPISA.y - 20))
    pygame.draw.line(lienzo, COLOR_CONTORNO, (615, REPISA.y - 15), (619, REPISA.y - 13))
    pygame.draw.rect(lienzo, (180, 150, 90), (482, REPISA.y - 16, 5, 16))
    pygame.draw.rect(lienzo, (230, 220, 200), (483, REPISA.y - 28, 3, 12))


def dibujar_ladrillos(lienzo: pygame.Surface) -> None:

    """LA PUERTA PEQUENA ABIERTA: DETRAS SOLO HAY LADRILLOS."""

    pygame.draw.rect(lienzo, (40, 20, 22), PUERTA.inflate(6, 4).move(0, -2))
    pygame.draw.rect(lienzo, (130, 56, 46), PUERTA)
    for fila, y in enumerate(range(PUERTA.y, PUERTA.bottom, 6)):
        pygame.draw.line(lienzo, (80, 36, 32), (PUERTA.x, y), (PUERTA.right - 1, y))
        for x in range(PUERTA.x + (fila % 2) * 6, PUERTA.right, 12):
            pygame.draw.line(lienzo, (80, 36, 32), (x, y), (x, y + 6))
    hoja = [(PUERTA.x, PUERTA.y), (PUERTA.x - 18, PUERTA.y + 6), (PUERTA.x - 18, PUERTA.bottom + 2),
            (PUERTA.x, PUERTA.bottom)]
    pygame.draw.polygon(lienzo, (86, 64, 60), hoja)
    pygame.draw.polygon(lienzo, COLOR_CONTORNO, hoja, 1)


def crear_fijo() -> pygame.Surface:

    lienzo = pygame.Surface((ANCHO, ALTO))
    salon_otro.dibujar_pared(lienzo)
    salon_otro.dibujar_piso(lienzo)
    dibujar_ladrillos(lienzo)
    dibujar_chimenea_grande(lienzo)
    brillo(lienzo, HOGAR.center, 130, (240, 130, 70), 70)

    gris = pygame.transform.grayscale(lienzo)
    gris.set_alpha(70)
    lienzo.blit(gris, (0, 0))

    # CORALINE LE DA LA ESPALDA A LA BOLA Y MIRA LOS LADRILLOS
    personajes.dibujar_coraline_chica(lienzo, X_CORALINE, Y_PISO, False)

    orillas_oscuras(lienzo)

    return lienzo


def dibujar_fuego(lienzo: pygame.Surface, tiempo: float) -> None:

    """LLAMAS GRANDES EN EL HOGAR."""

    base = HOGAR.bottom - 8
    for i in range(8):
        x = HOGAR.x + 12 + i * 11
        alto = 18 + int((math.sin(tiempo * 8 + i * 1.9) + 1) * 8)
        pygame.draw.polygon(lienzo, (220, 100, 40), [(x - 7, base), (x + 7, base), (x, base - alto)])
        pygame.draw.polygon(lienzo, (255, 200, 110), [(x - 3, base), (x + 3, base), (x, base - alto // 2)])
    pygame.draw.rect(lienzo, (60, 34, 26), (HOGAR.x + 8, base, HOGAR.width - 16, 6))


def dibujar_llamado(lienzo: pygame.Surface, tiempo: float) -> None:

    """DESTELLOS QUE SALEN DE LA BOLA HACIA LA ESPALDA DE CORALINE, COMO SI LA LLAMARAN."""

    for k in range(4):
        fase = (tiempo * 0.5 + k / 4) % 1
        x = int(BOLA[0] - RADIO_BOLA + (X_CORALINE + 14 - BOLA[0] + RADIO_BOLA) * fase)
        y = int(BOLA[1] + (Y_PISO - 70 - BOLA[1]) * fase + math.sin(fase * 8) * 6)
        color = mezclar((240, 250, 255), (120, 60, 70), fase)
        lienzo.set_at((x, y), color)
        lienzo.set_at((x - 1, y), color)
        lienzo.set_at((x + 1, y), color)
        lienzo.set_at((x, y - 1), color)
        lienzo.set_at((x, y + 1), color)


def dibujar_nervios(lienzo: pygame.Surface, tiempo: float) -> None:

    """UNA GOTITA DE SUDOR QUE RESBALA POR LA CABEZA DE CORALINE: LE CUESTA NO VOLTEAR."""

    fase = tiempo % 3
    if fase > 1.4:
        return
    x = X_CORALINE + 10
    y = Y_PISO - 84 + int(fase * 6)
    pygame.draw.circle(lienzo, (170, 210, 240), (x, y), 2)
    pygame.draw.polygon(lienzo, (170, 210, 240), [(x - 2, y), (x + 2, y), (x, y - 4)])
    lienzo.set_at((x - 1, y - 1), (240, 250, 255))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    dibujar_fuego(lienzo, tiempo)
    brillo(lienzo, BOLA, RADIO_BOLA + 14, (220, 240, 255), 50 + int(math.sin(tiempo * 2) * 30))
    salon_otro.dibujar_bola_nieve(lienzo, BOLA, RADIO_BOLA, tiempo)
    dibujar_llamado(lienzo, tiempo)
    dibujar_nervios(lienzo, tiempo)

    mostrar(ventana, lienzo)
