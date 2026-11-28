"""FONDO DIBUJADO CON CODIGO: "TENGO AMIGOS". EL HOMBRE DE RATAS SE DESARMA DE RISA.

El atico con el hombre de ratas (ratas_partes.py). Coraline aprieta las dos
canicas en el bolsillo (brillan tibias a traves del impermeable) y dice
"TENGO AMIGOS". El hombre de ratas se desarma en una carcajada y, mientras
todas sus ratas caen al piso, la rata de la canica aprovecha y se escapa por
la puerta. Se usa en cap10_r11.

Lo que se mueve: el brillo de las canicas en el bolsillo, el globo, el
hombre que se desarma y se arma (ciclo de 9 s de hombre_ratas.py) y, cuando
se cae, la rata de la canica corriendo a la puerta.
"""

import math

import pygame

from interfaz.fondos.pintura import mostrar
from interfaz.fondos import hombre_ratas
from interfaz.fondos import detalles_ramas
from interfaz.fondos import partes_ramas
from interfaz.fondos import ratas_partes

Y_PISO = ratas_partes.Y_PISO
X_CORALINE = 400
BOLSILLO = (X_CORALINE - 2, Y_PISO - 36)
BOCA = (X_CORALINE + 12, Y_PISO - 62)
PUERTA = ratas_partes.PUERTA

CAPAS = {}


def dibujar_bolsillo(lienzo: pygame.Surface, tiempo: float) -> None:

    """LA LUZ TIBIA DE LAS DOS CANICAS QUE SE ASOMA POR EL BOLSILLO (BLEND_ADD)."""

    late = (math.sin(tiempo * 3) + 1) / 2
    capa = pygame.Surface((30, 30))
    pygame.draw.circle(capa, (int(30 + late * 40), int(40 + late * 40), int(50 + late * 50)), (15, 15), 12)
    pygame.draw.circle(capa, (int(60 + late * 60), int(60 + late * 50), int(70 + late * 60)), (15, 15), 6)
    lienzo.blit(capa, (BOLSILLO[0] - 15, BOLSILLO[1] - 15), special_flags=pygame.BLEND_ADD)


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = ratas_partes.crear_base(X_CORALINE)

    tiempo = pygame.time.get_ticks() / 1000
    fase = tiempo % hombre_ratas.CICLO

    lienzo = CAPAS["fijo"].copy()

    dibujar_bolsillo(lienzo, tiempo)
    hombre_ratas.dibujar_hombre(lienzo, tiempo)

    if fase < 4.5:
        partes_ramas.globo_con_letras(lienzo, (480, 196), "TENGO AMIGOS", BOCA, False, escala=2)
    else:
        # LA CARCAJADA (JA) Y LA RATA DE LA CANICA QUE SE ESCAPA HACIA LA PUERTA
        avance = min(1.0, (fase - 4.5) / 2.5)
        x = int(ratas_partes.X_HOMBRE + (PUERTA.centerx - ratas_partes.X_HOMBRE) * avance)
        if avance < 1:
            ratas_partes.dibujar_rata_canica(lienzo, x, Y_PISO - 2, True, tiempo * 3)
            detalles_ramas.lineas_movimiento(lienzo, x - 24, Y_PISO - 20, 16, True, (200, 190, 220))
        for i in range(3):
            brinco = int(abs(math.sin(tiempo * 7 + i)) * 4)
            detalles_ramas.letras(lienzo, "JA", ratas_partes.X_HOMBRE - 40 + i * 26, 90 - i * 8 - brinco, (240, 120, 160), 2)
        detalles_ramas.marca_sorpresa(lienzo, X_CORALINE + 2, Y_PISO - 94)

    mostrar(ventana, lienzo)
