"""PARTES DE LA SALA DE LAS ACTRICES PARA LAS RAMAS DE LOS CAPITULOS 1 Y 2.

Las ramas del te con las vecinas (cap01_r08, r26 y cap02_r04, r19 a r24)
pasan en la sala de sala_actrices.py. Aqui esta lo que se repite:

- crear_sala(): la sala con la senorita Spink y la senorita Forcible en la
  pose que se pida, la mesita del te (si se quiere) y Coraline.
- ojos(): los ojos de las dos vecinas, que parpadean.
- boca_spink(), boca_forcible(): de donde salen sus globos.

Las posiciones son las de te_actrices.py.
"""

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, capa_vacia, pegar_con_contorno
from interfaz.fondos import personajes
from interfaz.fondos import sala_actrices
from interfaz.fondos import te_actrices
from interfaz.fondos import partes_ramas

Y_PISO = sala_actrices.Y_PISO
X_CORALINE = te_actrices.X_CORALINE
X_MESA = te_actrices.X_MESA
X_FORCIBLE = te_actrices.X_FORCIBLE
X_SPINK = te_actrices.X_SPINK
CABEZA_CORALINE = (X_CORALINE + 4, Y_PISO - 92)


def crear_sala(pose_spink: str, pose_forcible: str, palida: bool = False, con_mesa: bool = True,
               x_spink: int = X_SPINK, x_forcible: int = X_FORCIBLE, x_coraline: int = X_CORALINE,
               coraline_mira_derecha: bool = True) -> pygame.Surface:

    """LA SALA DE LAS VECINAS. x_forcible o x_spink en 0 dejan fuera a esa vecina."""

    lienzo = pygame.Surface((ANCHO, ALTO))
    sala_actrices.dibujar_sala(lienzo)

    capa = capa_vacia()
    if x_spink:
        personajes.dibujar_spink(capa, x_spink, pose_spink)
    pegar_con_contorno(lienzo, capa)

    capa = capa_vacia()
    if x_forcible:
        personajes.dibujar_forcible(capa, x_forcible, pose_forcible, palida)
    pegar_con_contorno(lienzo, capa)

    if con_mesa:
        capa = capa_vacia()
        sala_actrices.dibujar_mesa(capa, X_MESA, True)
        pegar_con_contorno(lienzo, capa)

    if x_coraline:
        sala_actrices.dibujar_coraline(lienzo, x_coraline, coraline_mira_derecha)

    sala_actrices.dibujar_luces(lienzo)
    partes_ramas.orillas(lienzo)

    return lienzo


def ojos(lienzo: pygame.Surface, tiempo: float, pose_forcible: str = "normal", palida: bool = False,
         enojada: bool = False, x_spink: int = X_SPINK, x_forcible: int = X_FORCIBLE) -> None:

    if x_spink:
        personajes.dibujar_ojos_spink(lienzo, x_spink, tiempo, enojada)
    if x_forcible:
        personajes.dibujar_ojos_forcible(lienzo, x_forcible, tiempo, pose_forcible, palida)


def boca_spink(x: int = X_SPINK) -> tuple:

    return (x + 1, 192)


def boca_forcible(x: int = X_FORCIBLE) -> tuple:

    return (x, 168)
