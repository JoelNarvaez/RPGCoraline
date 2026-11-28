"""FONDO DIBUJADO CON CODIGO: EL GATO BOSTEZA Y SE VA SIN DEJARSE TOCAR.

El jardin con niebla con el gato de gato_niebla.py. Coraline se le acerca; el gato la mira de arriba abajo, bosteza (un "AAH" que se estira) y se
aleja hacia la niebla, borrandose, sin dejarse tocar. Coraline se queda con
una gotita: los gatos de esta casa son tan raros como sus
vecinos. Se usa en cap02_r09.

Lo que se mueve (ciclo de 7 s): el bostezo, el gato que
se aleja y se desvanece en la niebla, y la niebla.
"""

import pygame

from interfaz.fondos.pintura import mostrar
from interfaz.fondos import personajes
from interfaz.fondos import gato_niebla
from interfaz.fondos import regreso_niebla
from interfaz.fondos import niebla_spink
from interfaz.fondos import detalles_ramas

Y_PISO = gato_niebla.Y_PISO
X_CORALINE = gato_niebla.X_CORALINE
X_GATO = gato_niebla.X_GATO

CAPAS = {}


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = gato_niebla.crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000
    fase = tiempo % 7

    lienzo = CAPAS["fijo"].copy()
    regreso_niebla.dibujar_foco(lienzo, tiempo)

    if fase < 4:
        personajes.dibujar_gato(lienzo, X_GATO, Y_PISO + 2, False, tiempo)
        if 1.5 < fase < 3.2:
            largo = min(4, int((fase - 1.5) * 4))
            detalles_ramas.letras(lienzo, "A" + "A" * largo + "H", X_GATO - 10, Y_PISO - 70, (230, 230, 240), 2)
    else:
        # SE ALEJA HACIA LA NIEBLA Y SE BORRA
        avance = (fase - 4) / 3
        gato = pygame.Surface(lienzo.get_size(), pygame.SRCALPHA)
        personajes.dibujar_gato(gato, X_GATO + int(avance * 80), Y_PISO + 2 - int(avance * 20), True, tiempo)
        gato.set_alpha(int(255 * (1 - avance)))
        lienzo.blit(gato, (0, 0))
        detalles_ramas.gotita(lienzo, X_CORALINE - 10, Y_PISO - 86)

    niebla_spink.dibujar_niebla(lienzo, tiempo)

    mostrar(ventana, lienzo)
