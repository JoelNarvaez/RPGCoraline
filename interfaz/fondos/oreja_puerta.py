"""FONDO DIBUJADO CON CODIGO: LA OREJA EN LA PUERTA. MUCHOS DEDOS RASCANDO... Y LUEGO NADA.

Acercamiento a la puerta pequena del salon de verdad, de noche
(manos_fantasma.py). Coraline tiene la oreja pegada a la madera y los ojos
muy abiertos. Del otro lado se oye un ruido pequeno: rasguitos que
aparecen y se borran por toda la puerta, muchos dedos rascando, con ondas
chiquitas. Luego el ruido se apaga, la puerta queda quieta y solo hay
silencio (tres puntitos). Se usa en cap11_r16.

Lo que se mueve (ciclo de 6 s): los rasguitos y sus ondas, que se van
apagando, el silencio despues, y Coraline que contiene la respiracion.
"""

import math

import pygame

from interfaz.fondos.pintura import mostrar
from interfaz.fondos import personajes
from interfaz.fondos import manos_fantasma
from interfaz.fondos import detalles_ramas
from interfaz.fondos import partes_ramas

PUERTA = manos_fantasma.PUERTA
Y_PISO = manos_fantasma.Y_PISO
X_CORALINE = PUERTA.x - 12

CAMARA_X = 290
CAMARA_Y = 160
CAMARA_ANCHO = 240
ESCALA = 640 / CAMARA_ANCHO

CICLO = 6.0
RASCA = 3.4                       # cuanto dura el ruido; despues, nada

CAPAS = {}


def en_pantalla(punto: tuple) -> tuple:

    return (int((punto[0] - CAMARA_X) * ESCALA), int((punto[1] - CAMARA_Y) * ESCALA))


def crear_fijo() -> pygame.Surface:

    salon = manos_fantasma.crear_fondo()
    manos_fantasma.dibujar_puerta(salon, 0)

    # CORALINE PEGADA A LA PUERTA: INCLINADA HACIA ELLA
    inclinada = pygame.transform.rotate(personajes.sprite_coraline_chica(True), -12)
    detalles_ramas.dibujar_sprite(salon, inclinada, X_CORALINE, Y_PISO)

    return detalles_ramas.camara(salon, CAMARA_X, CAMARA_Y, CAMARA_ANCHO)


def dibujar_rasguitos(lienzo: pygame.Surface, fase: float, tiempo: float) -> None:

    """RAYITAS DE UNAS QUE APARECEN EN LA MADERA, CADA VEZ MENOS, Y ONDITAS DE RUIDO."""

    if fase > RASCA:
        return

    apagando = 1 - fase / RASCA
    puerta = pygame.Rect(en_pantalla(PUERTA.topleft), (int(PUERTA.width * ESCALA), int(PUERTA.height * ESCALA)))

    for k in range(int(4 + apagando * 10)):
        semilla = int(tiempo * 8) + k * 7
        x = puerta.x + 20 + (semilla * 37) % max(puerta.width - 40, 1)
        y = puerta.y + 30 + (semilla * 53) % max(puerta.height - 60, 1)
        for i in range(4):
            pygame.draw.line(lienzo, (206, 196, 190), (x + i * 5, y), (x + i * 5 + 5, y + 12), 2)

    detalles_ramas.ondas(lienzo, (puerta.centerx, puerta.centery), tiempo * 2, (220, 220, 230), False, 3, 0.7)


def dibujar_silencio(lienzo: pygame.Surface, fase: float) -> None:

    """DESPUES DEL RUIDO: NADA. TRES PUNTITOS QUE APARECEN UNO A UNO."""

    if fase < RASCA + 0.4:
        return
    x, y = en_pantalla((PUERTA.centerx - 8, PUERTA.y + 10))
    for i in range(min(3, int((fase - RASCA - 0.4) / 0.4) + 1)):
        pygame.draw.rect(lienzo, (16, 12, 22), (x + i * 16 - 1, y - 1, 10, 10))
        pygame.draw.rect(lienzo, (236, 236, 240), (x + i * 16, y, 8, 8))


def dibujar_respiracion(lienzo: pygame.Surface, fase: float) -> None:

    """MIENTRAS HAY RUIDO, CORALINE NO RESPIRA: UNA GOTITA DE NERVIOS."""

    if fase < RASCA:
        x, y = en_pantalla((X_CORALINE - 10, Y_PISO - 84))
        detalles_ramas.gotita(lienzo, x, y + int((fase % 1.5) * 6))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000
    fase = tiempo % CICLO

    lienzo = CAPAS["fijo"].copy()
    dibujar_rasguitos(lienzo, fase, tiempo)
    dibujar_silencio(lienzo, fase)
    dibujar_respiracion(lienzo, fase)

    partes_ramas.orillas(lienzo)
    mostrar(ventana, lienzo)
