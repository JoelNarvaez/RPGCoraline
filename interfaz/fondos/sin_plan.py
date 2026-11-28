"""FONDO DIBUJADO CON CODIGO: DOS PASOS SIN EL GATO... Y SE ARREPIENTE.

El descanso de la escalera con la puerta del departamento (invitacion_gato.py).
Coraline da dos pasos hacia la puerta sin el gato, se detiene (sin el no
tiene plan: le sale una nube con un mapa en blanco) y regresa a mirarlo. El
gato la espera sentado junto a la puerta, parpadeando. Se usa en cap10_r15.

Lo que se mueve (ciclo de 6 s): Coraline camina dos pasos, se para, aparece
la nube con el papel en blanco y el signo "!", y regresa caminando; el gato
parpadea y la luz de la puerta late.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, capa_vacia, pegar_con_contorno, mostrar
from interfaz.fondos import personajes
from interfaz.fondos import escalera_otra
from interfaz.fondos import invitacion_gato
from interfaz.fondos import detalles_ramas
from interfaz.fondos import partes_ramas

Y_PISO = invitacion_gato.Y_PISO
PUERTA = invitacion_gato.PUERTA
X_GATO = 578
X_INICIO = 478
X_PARA = 530

CAPAS = {}


def crear_fijo() -> pygame.Surface:

    lienzo = pygame.Surface((ANCHO, ALTO))
    escalera_otra.dibujar_escalera(lienzo)

    invitacion_gato.dibujar_puerta(lienzo)

    partes_ramas.orillas(lienzo)

    return lienzo


def posicion(fase: float) -> tuple:

    """DONDE VA CORALINE Y HACIA DONDE MIRA: VA (0-1.5 s), SE PARA (1.5-4 s) Y REGRESA (4-5.5 s)."""

    if fase < 1.5:
        return (X_INICIO + int((X_PARA - X_INICIO) * fase / 1.5), True)
    if fase < 4:
        return (X_PARA, fase > 3)
    if fase < 5.5:
        return (X_PARA - int((X_PARA - X_INICIO) * (fase - 4) / 1.5), False)

    return (X_INICIO, False)


def dibujar_nube(lienzo: pygame.Surface, x: int) -> None:

    """LA NUBE CON UN PAPEL EN BLANCO: SIN EL GATO NO HAY PLAN."""

    nube = pygame.Rect(x - 40, Y_PISO - 150, 50, 36)
    detalles_ramas.nube(lienzo, nube, (x + 2, Y_PISO - 92))
    capa = capa_vacia()
    pygame.draw.polygon(capa, (250, 248, 240), [(nube.centerx - 9, nube.centery - 8), (nube.centerx + 9, nube.centery - 8),
                                                (nube.centerx + 9, nube.centery + 8), (nube.centerx - 9, nube.centery + 8)])
    pegar_con_contorno(lienzo, capa)


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000
    fase = tiempo % 6

    lienzo = CAPAS["fijo"].copy()

    fuerza = 20 + int((math.sin(tiempo * 1.5) + 1) * 10)
    detalles_ramas.luz(lienzo, (PUERTA.centerx, Y_PISO), 24, (255, 210, 140), fuerza)

    personajes.dibujar_gato(lienzo, X_GATO, Y_PISO, False, tiempo)

    x, mira = posicion(fase)
    caminando = fase < 1.5 or 4 < fase < 5.5
    brinco = int(abs(math.sin(tiempo * 10)) * 2) if caminando else 0
    personajes.dibujar_coraline_chica(lienzo, x, Y_PISO - brinco, mira)

    if 1.6 < fase < 4:
        dibujar_nube(lienzo, x)
        if fase > 2.6:
            partes_ramas.letras_al_reves(lienzo, "!", x + 14, Y_PISO - 112, (250, 220, 120), 2)

    mostrar(ventana, lienzo)
