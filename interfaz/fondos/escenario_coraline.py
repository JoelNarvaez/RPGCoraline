"""FONDO DIBUJADO CON CODIGO: CORALINE SUBE AL ESCENARIO DEL TEATRO.

El teatro de teatro_vecinas.py, pero Coraline esta parada en medio del
escenario, bajo un reflector. Las dos actrices jovenes se detuvieron a media
frase y la miran sin parpadear. Abajo, todos los perros gruñen al mismo
tiempo, como un solo perro, con los ojos rojos. Se usa en cap04_r03.

Lo que se mueve: los perros brincan todos juntos, las rayitas de gruñido
salen al mismo tiempo y los focos del arco parpadean.
"""

import math

import pygame

from interfaz.fondos.pintura import mostrar
from interfaz.fondos import teatro_vecinas
from interfaz.fondos import teatro_ramas
from interfaz.fondos import personajes
from interfaz.fondos import detalles_ramas

X_CORALINE = 514
X_SPINK = 436
X_FORCIBLE = 596

CAPAS = {}


def crear_fijo() -> pygame.Surface:

    lienzo = teatro_vecinas.crear_fijo().copy()

    teatro_ramas.ambiente(lienzo, (30, 6, 20, 50))

    personajes.dibujar_spink_joven(lienzo, X_SPINK, teatro_ramas.Y_ESCENARIO)
    personajes.dibujar_forcible_joven(lienzo, X_FORCIBLE, teatro_ramas.Y_ESCENARIO)

    detalles_ramas.reflector(lienzo, (X_CORALINE, teatro_ramas.Y_ESCENARIO), 70, (255, 236, 200), 120)
    personajes.dibujar_coraline_chica(lienzo, X_CORALINE, teatro_ramas.Y_ESCENARIO, True)

    return lienzo


def dibujar_grunidos(lienzo: pygame.Surface, tiempo: float) -> None:

    """RAYITAS EN ZIGZAG SOBRE CADA PERRO, TODAS AL MISMO TIEMPO."""

    if math.sin(tiempo * 3) < 0:
        return

    for x, y, desfase in teatro_ramas.lugares_perros(tiempo, True):
        base = (x - 46, y - 32)
        puntos = [(base[0] + i * 3, base[1] - (i % 2) * 3) for i in range(4)]
        pygame.draw.lines(lienzo, (230, 80, 80), False, puntos, 1)


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    teatro_vecinas.dibujar_focos(lienzo, tiempo)
    teatro_ramas.dibujar_perros(lienzo, tiempo, True, (230, 40, 40))
    dibujar_grunidos(lienzo, tiempo)

    # A CORALINE LE SUDA LA SIEN
    if tiempo % 3 < 2:
        detalles_ramas.gotita(lienzo, X_CORALINE - 10, teatro_ramas.Y_ESCENARIO - 82)

    detalles_ramas.luz(lienzo, (X_CORALINE, 170), 40, (255, 240, 220), 16)

    mostrar(ventana, lienzo)
