"""FONDO DIBUJADO CON CODIGO: "SOMOS LO QUE ELLA DEJO", CON DOS VOCES A LA VEZ.

El teatro abandonado (teatro_partes.py). Coraline alumbra el escenario con la
linterna bajita, para no molestarla, y le pregunta quien es. Las dos cabezas
de la criatura contestan al mismo tiempo: la del chongo dice "SOMOS LO QUE"
y la de los rizos "ELLA DEJO". Coraline siente mas lastima que miedo: le sale
una lagrima. Se usa en cap08_r15.

Lo que se mueve: las bocas de las dos cabezas se abren por turnos, los globos
salen juntos y tiemblan un poco (dos voces encimadas), la luz de la linterna
y los ojos de los perros.
"""

import math

import pygame

from interfaz.fondos.pintura import mostrar
from interfaz.fondos import personajes
from interfaz.fondos import teatro_abandonado
from interfaz.fondos import partes_ramas
from interfaz.fondos import teatro_partes

X_CORALINE = teatro_abandonado.X_CORALINE
Y_CORALINE = teatro_abandonado.Y_CORALINE
LINTERNA = (X_CORALINE + 16, Y_CORALINE - 42)
CABEZAS = [(teatro_partes.X_CRIATURA - 14, teatro_partes.Y_ESCENARIO - 70),
           (teatro_partes.X_CRIATURA + 14, teatro_partes.Y_ESCENARIO - 74)]

CAPAS = {}


def crear_fijo() -> pygame.Surface:

    lienzo = teatro_partes.crear_base()
    personajes.dibujar_coraline_chica(lienzo, X_CORALINE, Y_CORALINE, True)
    teatro_partes.dibujar_linterna(lienzo, LINTERNA[0], LINTERNA[1], -0.45, True)

    return lienzo


def dibujar_bocas(lienzo: pygame.Surface, tiempo: float) -> None:

    """CADA CABEZA ABRE LA BOCA A SU RITMO (LAS DOS HABLAN A LA VEZ, PERO NO IGUAL)."""

    for i in range(len(CABEZAS)):
        cx, cy = CABEZAS[i]
        if math.sin(tiempo * 9 + i * 1.3) > 0:
            pygame.draw.rect(lienzo, (40, 30, 36), (cx - 2, cy + 4, 5, 3))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000
    fase = tiempo % 6

    lienzo = CAPAS["fijo"].copy()

    teatro_partes.cono_de_luz(lienzo, LINTERNA, -0.45, 150, 0.2, 110)
    teatro_abandonado.dibujar_criatura(lienzo, tiempo, 0)
    dibujar_bocas(lienzo, tiempo)
    teatro_abandonado.dibujar_ojos_perros(lienzo, tiempo, (220, 220, 160))

    if fase > 0.8:
        temblor = int(math.sin(tiempo * 30))
        partes_ramas.globo_con_letras(lienzo, (500 + temblor, 112), "SOMOS LO QUE", (CABEZAS[0][0] - 4, CABEZAS[0][1] - 8),
                                      False, (226, 222, 214), (60, 50, 60), 2)
        partes_ramas.globo_con_letras(lienzo, (590 - temblor, 90), "ELLA DEJÓ", (CABEZAS[1][0] + 2, CABEZAS[1][1] - 10),
                                      False, (206, 202, 196), (60, 50, 60), 2)

    if fase > 3:
        partes_ramas.lagrimas(lienzo, X_CORALINE + 8, Y_CORALINE - 68, tiempo)

    mostrar(ventana, lienzo)
