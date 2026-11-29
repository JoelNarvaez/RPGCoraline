"""FONDO DIBUJADO CON CODIGO: DIEZ TRAMPAS VOLTEADAS, EN FILA, COMO SOLDADITOS.

El salon de manana (algo_bajo_muebles.py), con el sofa. Las
diez ratoneras amanecieron boca abajo, en fila perfecta frente al sofa,
como soldaditos formados; en la primera hasta pusieron el queso como
banderita. Coraline, en pijama, las mira desde un lado y suspira: eso no se
atrapa con queso. Se usa en cap12_r16.

Lo que se mueve: las trampas que parece que marchan (suben y bajan una
detras de otra), la banderita y el suspiro de Coraline.
"""

import math

import pygame

from interfaz.fondos.pintura import mostrar
from interfaz.fondos import algo_bajo_muebles
from interfaz.fondos import casa_ramas
from interfaz.fondos import detalles_ramas
from interfaz.fondos import partes_ramas

Y_PISO = algo_bajo_muebles.Y_PISO
SOFA_DX = 0
X_CORALINE = 614

CAPAS = {}


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        lienzo = casa_ramas.salon_manana(SOFA_DX)
        detalles_ramas.dibujar_sprite(lienzo, detalles_ramas.sprite_pijama(False), X_CORALINE, Y_PISO)
        CAPAS["fijo"] = lienzo

    tiempo = pygame.time.get_ticks() / 1000
    lienzo = CAPAS["fijo"].copy()

    for k in range(10):
        marcha = 1 if math.sin(tiempo * 6 - k * 0.7) > 0.6 else 0
        casa_ramas.trampa(lienzo, 300 + k * 30, Y_PISO + 34 - marcha * 2, "volteada", 2, k == 0)

    # EL SUSPIRO: UNA NUBECITA QUE SALE Y SE BORRA
    fase = (tiempo % 3) / 3
    if fase < 0.6:
        capa = pygame.Surface((14, 8), pygame.SRCALPHA)
        pygame.draw.ellipse(capa, (240, 240, 250, int(200 * (1 - fase / 0.6))), capa.get_rect())
        lienzo.blit(capa, (X_CORALINE - 28 - int(fase * 16), Y_PISO - 62 - int(fase * 10)))

    partes_ramas.orillas(lienzo)
    mostrar(ventana, lienzo)
