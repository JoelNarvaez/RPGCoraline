"""FONDO DIBUJADO CON CODIGO: LA LINTERNA, JUNTO A UN BRAZO PALIDO.

El teatro abandonado (teatro_partes.py). Coraline regreso hacia el escenario
por algo que dejo: su linterna esta tirada en la orilla de la tarima,
todavia prendida... justo junto a una de las manos palidas de la
criatura. Los perros del publico voltean a verla, todos a la vez: sus ojos
se ponen rojos y les salen signos de alarma. Se usa en cap08_r05.

Lo que se mueve: la luz de la linterna en el piso, la criatura que respira y el giro de los perros
(cada 5 s voltean de golpe).
"""

import math

import pygame

from interfaz.fondos.pintura import mostrar
from interfaz.fondos import personajes
from interfaz.fondos import teatro_abandonado
from interfaz.fondos import detalles_ramas
from interfaz.fondos import teatro_partes

X_CORALINE = 440
Y_CORALINE = teatro_abandonado.Y_CORALINE
LINTERNA = (teatro_partes.X_CRIATURA - 46, teatro_partes.Y_ESCENARIO - 3)   # junto a una mano de la criatura
PERROS = teatro_abandonado.PERROS

CAPAS = {}


def crear_fijo() -> pygame.Surface:

    lienzo = teatro_partes.crear_base()
    personajes.dibujar_coraline_chica(lienzo, X_CORALINE, Y_CORALINE, True)

    return lienzo


def dibujar_perros_voltean(lienzo: pygame.Surface, tiempo: float) -> None:

    """LOS OJOS DE TODOS LOS PERROS SE VUELVEN ROJOS A LA VEZ Y SE QUEDAN MIRANDO A CORALINE."""

    fase = tiempo % 5

    if fase < 1.5:
        teatro_abandonado.dibujar_ojos_perros(lienzo, tiempo, (220, 220, 160))
        return

    for x, y in PERROS:
        mira = 1 if x < X_CORALINE else -1
        pygame.draw.rect(lienzo, (230, 50, 50), (x - 36 + mira, y - 21, 3, 2))

        if fase < 2.2:
            detalles_ramas.marca_sorpresa(lienzo, x - 34, y - 28, (240, 200, 200))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    teatro_abandonado.dibujar_criatura(lienzo, tiempo, 0)

    # LA LUZ DE LA LINTERNA TIRADA, QUE ALUMBRA LA TARIMA HACIA LA IZQUIERDA
    teatro_partes.cono_de_luz(lienzo, (LINTERNA[0] - 6, LINTERNA[1]), math.pi + 0.08, 70, 0.18, 90)
    teatro_partes.dibujar_linterna(lienzo, LINTERNA[0], LINTERNA[1], math.pi, True)

    dibujar_perros_voltean(lienzo, tiempo)
    detalles_ramas.gotita(lienzo, X_CORALINE - 12, Y_CORALINE - 86)

    mostrar(ventana, lienzo)
