"""FONDO DIBUJADO CON CODIGO: EL GATO EXPLICA QUE LE GUSTA "ALGO QUE QUERER".

La conversacion de gato_dialogo se pone seria: la noche se enfria y se
oscurece, el gato se lame una pata antes de hablar y en una nube aparece lo
que cuenta: la otra madre (pelo negro y ojos de boton) abrazando un corazon
que se agrieta cuando "se cansa de quererlo". Se usa en cap04_r10.

Lo que se mueve: la pata del gato sube y baja con la lengua de fuera, el
corazon de la nube late, se parte y vuelve a empezar (ciclo de 6 s).
"""

import math

import pygame

from interfaz.fondos.pintura import brillo, mostrar
from interfaz.fondos import exterior_gato
from interfaz.fondos import gato_dialogo
from interfaz.fondos import personajes
from interfaz.fondos import detalles_ramas

X_GATO = gato_dialogo.X_GATO
Y_GATO = gato_dialogo.Y_GATO
NUBE = pygame.Rect(436, 86, 118, 74)

PIEL_OTRA = (236, 226, 220)
PELO_OTRA = (24, 20, 28)

CAPAS = {}


def dibujar_otra_madre_chiquita(lienzo: pygame.Surface, x: int, y: int) -> None:

    """LA CARA DE LA OTRA MADRE EN MINIATURA: MELENITA NEGRA, CARA PALIDA Y DOS BOTONES."""

    pygame.draw.ellipse(lienzo, PELO_OTRA, (x - 13, y - 14, 26, 30))
    pygame.draw.ellipse(lienzo, PIEL_OTRA, (x - 9, y - 8, 18, 22))
    pygame.draw.rect(lienzo, PELO_OTRA, (x - 10, y - 9, 20, 5))

    for dx in (-4, 4):
        pygame.draw.circle(lienzo, (30, 24, 30), (x + dx, y + 2), 3)
        pygame.draw.rect(lienzo, (120, 110, 120), (x + dx - 1, y + 1, 1, 1))

    pygame.draw.arc(lienzo, (170, 40, 60), (x - 5, y + 6, 10, 5), 3.4, 6.0, 1)

    # LOS HOMBROS Y LOS BRAZOS QUE ABRAZAN EL CORAZON
    pygame.draw.rect(lienzo, (60, 34, 40), (x - 12, y + 15, 24, 12), border_top_left_radius=6, border_top_right_radius=6)
    pygame.draw.line(lienzo, PIEL_OTRA, (x + 10, y + 18), (x + 22, y + 22), 2)


def dibujar_corazon(lienzo: pygame.Surface, tiempo: float) -> None:

    """EL CORAZON QUE LA OTRA MADRE QUIERE: LATE, SE AGRIETA Y SE PARTE EN DOS."""

    fase = tiempo % 6
    x, y = NUBE.x + 70, NUBE.y + 26

    if fase < 3:
        tamano = 3 if (fase * 2) % 1 < 0.5 else 2
        detalles_ramas.corazon(lienzo, x + (3 - tamano) * 3, y + (3 - tamano) * 3, (210, 40, 60), tamano)
        return

    # SE PARTE: DOS MITADES QUE SE SEPARAN Y SE PONEN GRISES
    abre = min(int((fase - 3) * 4), 5)
    color = (210, 40, 60) if fase < 4 else (120, 110, 120)

    mitad = pygame.Surface((21, 18), pygame.SRCALPHA)
    detalles_ramas.corazon(mitad, 0, 0, color, 3)

    lienzo.blit(mitad, (x - abre, y + abre // 2), (0, 0, 10, 18))
    lienzo.blit(mitad, (x + 10 + abre, y + abre // 2), (10, 0, 11, 18))


def crear_fijo() -> pygame.Surface:

    lienzo = gato_dialogo.crear_fijo().copy()

    # LA NOCHE SE ENFRIA: UNA CAPA AZUL OSCURO Y UNA LUZ FRIA SOBRE EL GATO
    detalles_ramas.oscurecer(lienzo, (14, 16, 44, 90))
    brillo(lienzo, (X_GATO - 10, 230), 70, (150, 170, 230), 26)

    detalles_ramas.nube(lienzo, NUBE, (X_GATO - 12, Y_GATO - 76))
    dibujar_otra_madre_chiquita(lienzo, NUBE.x + 40, NUBE.y + 30)

    return lienzo


def dibujar_pata(lienzo: pygame.Surface, tiempo: float) -> None:

    """EL GATO SE LAME LA PATA: LA PATA SUBE A LA BOCA Y SALE UNA LENGUITA ROSA."""

    subida = (math.sin(tiempo * 3) + 1) / 2
    x = X_GATO - 16
    y = Y_GATO - 22 - int(subida * 14)

    pygame.draw.ellipse(lienzo, (16, 14, 20), (x - 4, y, 10, 22))
    pygame.draw.ellipse(lienzo, (40, 36, 46), (x - 3, y + 1, 4, 4))

    if subida > 0.7:
        pygame.draw.rect(lienzo, (236, 120, 150), (x - 1, y - 3, 3, 3))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    exterior_gato.dibujar_luces(lienzo, tiempo)
    personajes.dibujar_gato(lienzo, X_GATO, Y_GATO, False, tiempo)
    dibujar_pata(lienzo, tiempo)
    dibujar_corazon(lienzo, tiempo)

    mostrar(ventana, lienzo)
