"""FONDO DIBUJADO CON CODIGO: LOS GUANTES ESCONDIDOS... Y LA CAJERA LOS LEVANTA.

La tienda de ropa con la caja (tienda_partes.py). Coraline escondio los
guantes entre las camisas grises, pero la cajera los encontro: su mano sale
detras del mostrador levantando los guantes verdes, que brillan, para que
todos los vean (signos de "!"). La mama mira a Coraline con las cejas muy
arriba, y a Coraline le sale la gotita. Se usa en cap03_r09.

Lo que se mueve: la mano de la cajera que levanta los guantes, el brillo
verde, los signos de "!", las cejas de la mama y la gotita.
"""

import math

import pygame

from interfaz.fondos.pintura import capa_vacia, pegar_con_contorno, mostrar
from interfaz.fondos import tienda_ropa
from interfaz.fondos import detalles_ramas
from interfaz.fondos import tienda_partes

CAJA = tienda_partes.CAJA
X_MAMA = 544
Y_PISO = tienda_partes.Y_PISO

CAPAS = {}


def dibujar_guantes_arriba(lienzo: pygame.Surface, tiempo: float) -> None:

    sube = min(1.0, (tiempo % 6) / 1.2)
    x = CAJA.x + 48
    y = CAJA.y - int(sube * 40)

    capa = capa_vacia()
    pygame.draw.line(capa, (232, 190, 160), (x, CAJA.y + 4), (x, y + 6), 4)
    pygame.draw.ellipse(capa, (120, 240, 110), (x - 9, y - 6, 9, 12))
    pygame.draw.ellipse(capa, (120, 240, 110), (x + 1, y - 6, 9, 12))
    pegar_con_contorno(lienzo, capa)

    late = (math.sin(tiempo * 4) + 1) / 2
    detalles_ramas.luz(lienzo, (x, y), 22, (150, 255, 140), int(20 + late * 40))

    if sube >= 1:
        for i, dx in enumerate((-18, 18)):
            if math.sin(tiempo * 6 + i) > 0:
                detalles_ramas.letras(lienzo, "!", x + dx, y - 12, (250, 240, 200), 2)


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = tienda_partes.crear_tienda(X_MAMA, False, True)

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()
    tienda_ropa.dibujar_lampara_fallando(lienzo, tiempo)
    dibujar_guantes_arriba(lienzo, tiempo)

    # LAS CEJAS DE LA MAMA, MUY ARRIBA
    x, y = tienda_partes.boca_mama(X_MAMA)
    sube = 2 if math.sin(tiempo * 3) > 0 else 0
    pygame.draw.line(lienzo, (40, 30, 30), (x - 6, y - 22 - sube), (x - 2, y - 24 - sube))
    pygame.draw.line(lienzo, (40, 30, 30), (x + 2, y - 24 - sube), (x + 6, y - 22 - sube))

    detalles_ramas.gotita(lienzo, tienda_partes.X_CORALINE - 10, Y_PISO - 88)

    mostrar(ventana, lienzo)
