"""FONDO DIBUJADO CON CODIGO: EL RATON CHILLA "¡CUIDADO!" Y SE ESCONDE.

El atico del anciano (atico_partes.py) de cerca, al doble: el hombro del
anciano con el raton encima y la cabeza de Coraline que se acerca a
escuchar. El raton chilla muy rapido (rayitas) y, por un instante, se
entiende una sola palabra: "¡CUIDADO!". Luego se mete en el bolsillo del
anciano y no vuelve a salir; a Coraline se le acelera el corazon. Se usa en
cap02_r15.

Lo que se mueve (ciclo de 6 s): el chillido, el globo, el raton que baja al
bolsillo y desaparece, y el latido (corazoncito) de Coraline.
"""

import math

import pygame

from interfaz.fondos.pintura import mostrar
from interfaz.fondos import atico_ratones
from interfaz.fondos import detalles_ramas
from interfaz.fondos import partes_ramas
from interfaz.fondos import atico_partes

HOMBRO = atico_partes.HOMBRO
BOLSILLO = (HOMBRO[0] - 4, HOMBRO[1] + 50)
ACERCAMIENTO = (316, 60)


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    tiempo = pygame.time.get_ticks() / 1000
    fase = tiempo % 6

    lienzo = atico_partes.nuevo_lienzo()
    atico_partes.dibujar_base(lienzo, tiempo)

    if fase < 3:
        atico_ratones.dibujar_raton(lienzo, HOMBRO[0], HOMBRO[1], False)
        if int(tiempo * 12) % 2:
            detalles_ramas.lineas_movimiento(lienzo, HOMBRO[0] - 14, HOMBRO[1] - 10, 8, True, (250, 240, 230))
        if fase > 1:
            partes_ramas.globo_con_letras(lienzo, (HOMBRO[0] + 18, HOMBRO[1] - 30), "¡CUIDADO!", (HOMBRO[0] - 6, HOMBRO[1] - 6), False)
    elif fase < 4:
        baja = (fase - 3)
        x = HOMBRO[0] + int((BOLSILLO[0] - HOMBRO[0]) * baja)
        y = HOMBRO[1] + int((BOLSILLO[1] - HOMBRO[1]) * baja)
        atico_ratones.dibujar_raton(lienzo, x, y, False)

    # EL CORAZON DE CORALINE SE ACELERA
    if fase > 3.5:
        late = 1 if math.sin(tiempo * 14) > 0 else 2
        x, y = atico_partes.CABEZA_CORALINE
        detalles_ramas.corazon(lienzo, x + 14, y + 6, (230, 60, 90), late)

    mostrar(ventana, partes_ramas.acercar(lienzo, ACERCAMIENTO[0], ACERCAMIENTO[1]))
