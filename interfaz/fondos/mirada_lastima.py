"""FONDO DIBUJADO CON CODIGO: LAS VECINAS SE CALLAN Y LA MIRAN CON LASTIMA.

La sala de las actrices con la mesita del te (sala_ramas.py), pero la luz
baja y todo se enfria. Las dos vecinas se quedan calladas (globos con tres
puntitos) y le ponen cejas tristes a Coraline, como a alguien que esta a
punto de perderse en el bosque. A Coraline se le borra la sonrisa: le sale
una nubecita gris encima. Se usa en cap02_r04.

Lo que se mueve: el silencio (los globos de puntitos que salen por turnos),
el vapor del te que se va apagando, la nubecita gris y los parpadeos.
"""

import math

import pygame

from interfaz.fondos.pintura import capa_vacia, pegar_con_contorno, mostrar
from interfaz.fondos import sala_actrices
from interfaz.fondos import detalles_ramas
from interfaz.fondos import sala_ramas

CAPAS = {}


def crear_fijo() -> pygame.Surface:

    lienzo = sala_ramas.crear_sala("normal", "normal")

    # LA LUZ BAJA Y SE ENFRIA
    detalles_ramas.oscurecer(lienzo, (30, 30, 60, 70))

    # CEJAS TRISTES (CAIDAS HACIA AFUERA) SOBRE LOS OJOS DE LAS DOS
    color = (70, 50, 50)
    for x, y in [(sala_ramas.X_SPINK - 6, 174), (sala_ramas.X_SPINK + 8, 174),
                 (sala_ramas.X_FORCIBLE - 7, 150), (sala_ramas.X_FORCIBLE + 7, 150)]:
        lado = -1 if x < (sala_ramas.X_SPINK if y == 174 else sala_ramas.X_FORCIBLE) else 1
        pygame.draw.line(lienzo, color, (x - 3 * lado, y - 1), (x + 3 * lado, y + 1))

    return lienzo


def dibujar_nubecita(lienzo: pygame.Surface, tiempo: float) -> None:

    x, y = sala_ramas.CABEZA_CORALINE
    y = y - 14 + int(math.sin(tiempo * 1.5) * 1.5)
    capa = capa_vacia()
    for dx, r in [(-6, 5), (0, 7), (7, 5)]:
        pygame.draw.circle(capa, (120, 124, 140), (x + dx, y), r)
    pegar_con_contorno(lienzo, capa)


def dibujar_puntitos(lienzo: pygame.Surface, boca: tuple, centro: tuple, cuantos: int) -> None:

    rect = pygame.Rect(0, 0, 26, 14)
    rect.center = centro
    detalles_ramas.burbuja(lienzo, rect, boca)
    for i in range(cuantos):
        pygame.draw.rect(lienzo, detalles_ramas.COLOR_TINTA, (rect.x + 6 + i * 6, rect.centery - 1, 2, 2))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    if tiempo % 4 < 2.5:
        sala_actrices.dibujar_vapor(lienzo, sala_ramas.X_MESA + 7, 220, tiempo)

    puntos = int(tiempo * 1.5) % 4
    dibujar_puntitos(lienzo, sala_ramas.boca_forcible(), (sala_ramas.X_FORCIBLE - 20, 130), puntos)
    dibujar_puntitos(lienzo, sala_ramas.boca_spink(), (sala_ramas.X_SPINK - 8, 150), (puntos + 2) % 4)

    sala_ramas.ojos(lienzo, tiempo)
    dibujar_nubecita(lienzo, tiempo)

    mostrar(ventana, lienzo)
