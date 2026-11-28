"""FONDO DIBUJADO CON CODIGO: TODOS SUS PERROS FUERON PERROS DE TEATRO.

El jardin con niebla con la senorita Spink (niebla_spink.py). Ella cuenta que
sus perros sabian sentarse justo cuando caia el telon: en su nube, un telon
rojo que baja y un perrito que se sienta al mismo tiempo. Al perrito mas
cercano a Coraline le salen corazoncitos. Se usa en cap02_r11.

Lo que se mueve (ciclo de 4 s): el telon que baja y sube en la nube, el
perrito de la nube que se sienta, los corazoncitos, la
niebla y los ojos de Spink.
"""

import pygame

from interfaz.fondos.pintura import mostrar
from interfaz.fondos import personajes
from interfaz.fondos import niebla_spink
from interfaz.fondos import detalles_ramas

X_SPINK = niebla_spink.X_SPINK
X_CORALINE = niebla_spink.X_CORALINE
Y_PISO = niebla_spink.Y_PISO
NUBE = pygame.Rect(470, 80, 70, 52)

CAPAS = {}


def dibujar_telon(lienzo: pygame.Surface, tiempo: float) -> None:

    detalles_ramas.nube(lienzo, NUBE, (X_SPINK - 2, 168))
    x, y = NUBE.centerx, NUBE.bottom - 14
    fase = (tiempo % 4) / 4
    baja = int(min(1.0, fase * 2) * 22) if fase < 0.75 else int((1 - (fase - 0.75) * 4) * 22)

    sentado = baja > 18
    pygame.draw.rect(lienzo, (24, 20, 28), (x - 5, y - (4 if sentado else 6), 10, 4 if sentado else 6))
    pygame.draw.rect(lienzo, (24, 20, 28), (x + 3, y - (8 if sentado else 10), 4, 4))

    pygame.draw.rect(lienzo, (190, 40, 50), (NUBE.x + 12, NUBE.y + 8, NUBE.width - 24, baja))
    pygame.draw.line(lienzo, (230, 190, 80), (NUBE.x + 12, NUBE.y + 8 + baja), (NUBE.right - 12, NUBE.y + 8 + baja))


def dibujar_carino(lienzo: pygame.Surface, tiempo: float) -> None:

    perro = niebla_spink.PERROS[0]
    fase = (tiempo * 0.5) % 1
    detalles_ramas.corazon(lienzo, perro - 10, Y_PISO - 40 - int(fase * 16), (240, 120, 150))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = niebla_spink.crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()
    niebla_spink.dibujar_perros(lienzo, tiempo)
    personajes.dibujar_ojos_spink(lienzo, X_SPINK, tiempo, False)
    dibujar_carino(lienzo, tiempo)
    niebla_spink.dibujar_niebla(lienzo, tiempo)
    dibujar_telon(lienzo, tiempo)

    mostrar(ventana, lienzo)
