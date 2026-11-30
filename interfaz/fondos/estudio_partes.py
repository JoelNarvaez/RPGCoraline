"""PARTES DEL ESTUDIO LLUVIOSO PARA LAS RAMAS DEL CAPITULO 1."""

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
