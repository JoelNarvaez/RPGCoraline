"""PARTES DEL ESTUDIO LLUVIOSO PARA LAS RAMAS DEL CAPITULO 1.

Las ramas con el papa ocupado (cap01_r04, r15 y r17) pasan en la sala de
estudio_lluvioso.py: Coraline en el banco de la ventana y el papa de espaldas
en la computadora. dibujar_base() pinta todo eso con su lluvia y su monitor
(sin relampagos), para que cada rama le ponga encima lo suyo.
"""

import pygame

from interfaz.fondos import estudio_lluvioso

CABEZA_PAPA = (586, 194)
CAPAS = {}


def dibujar_base(lienzo: pygame.Surface, tiempo: float, con_pantalla: bool = True) -> None:

    if "cielo" not in CAPAS:
        CAPAS["cielo"] = estudio_lluvioso.crear_cielo()
        CAPAS["frente"] = estudio_lluvioso.crear_frente()

    lienzo.blit(CAPAS["cielo"], (0, 0))
    estudio_lluvioso.dibujar_lluvia(lienzo, tiempo)
    lienzo.blit(CAPAS["frente"], (0, 0))

    if con_pantalla:
        estudio_lluvioso.dibujar_pantalla(lienzo, tiempo)
