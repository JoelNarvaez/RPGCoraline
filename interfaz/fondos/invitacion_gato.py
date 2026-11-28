"""FONDO DIBUJADO CON CODIGO: EL GATO ESPERA UNA INVITACION EN LA PUERTA.

El descanso de la escalera (escalera_otra.py), ahora con la puerta del
departamento al fondo. El gato camino al lado de Coraline sin mirarla y se
sento frente a la puerta, muy digno, con la cola enroscada en las patas.
Espera: algo le dice a Coraline que no va a entrar si no lo invitan bien. En
su globo solo hay tres puntitos. Se usa en cap10_r13.

Lo que se mueve: los tres puntitos que aparecen uno por uno, el gato que
parpadea despacio, la luz que sale por debajo de la puerta y el polvo.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, capa_vacia, pegar_con_contorno, mostrar
from interfaz.fondos import personajes
from interfaz.fondos import escalera_otra
from interfaz.fondos import gato_canica
from interfaz.fondos import detalles_ramas
from interfaz.fondos import partes_ramas

Y_PISO = gato_canica.Y_PISO
X_CORALINE = 500
X_GATO = 584
PUERTA = pygame.Rect(596, Y_PISO - 86, 40, 86)

CAPAS = {}


def dibujar_puerta(lienzo: pygame.Surface) -> None:

    """LA PUERTA DE MADERA DEL DEPARTAMENTO, CON DOS TABLEROS Y PERILLA DORADA (TAMBIEN EN sin_plan.py)."""

    capa = capa_vacia()
    pygame.draw.rect(capa, escalera_otra.COLOR_MADERA_OSCURA, PUERTA.inflate(6, 4).move(0, -2))
    pygame.draw.rect(capa, escalera_otra.COLOR_MADERA, PUERTA)
    for y in (PUERTA.y + 10, PUERTA.y + 46):
        pygame.draw.rect(capa, escalera_otra.COLOR_MADERA_OSCURA, (PUERTA.x + 6, y, PUERTA.width - 12, 30), 1)
    pygame.draw.circle(capa, (220, 180, 90), (PUERTA.x + 8, PUERTA.centery + 6), 2)
    pegar_con_contorno(lienzo, capa)


def crear_fijo() -> pygame.Surface:

    lienzo = pygame.Surface((ANCHO, ALTO))
    escalera_otra.dibujar_escalera(lienzo)
    dibujar_puerta(lienzo)

    personajes.dibujar_coraline_chica(lienzo, X_CORALINE, Y_PISO, True)
    partes_ramas.orillas(lienzo)

    return lienzo


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    # LA LUZ TIBIA QUE SE ASOMA POR DEBAJO DE LA PUERTA
    fuerza = 20 + int((math.sin(tiempo * 1.5) + 1) * 10)
    detalles_ramas.luz(lienzo, (PUERTA.centerx, Y_PISO), 24, (255, 210, 140), fuerza)

    personajes.dibujar_gato(lienzo, X_GATO, Y_PISO, False, tiempo)

    # SU GLOBO: TRES PUNTITOS QUE SALEN UNO POR UNO (ESPERA, MUY DIGNO)
    puntos = int(tiempo * 1.5) % 4
    if puntos > 0:
        rect = pygame.Rect(X_GATO - 28, Y_PISO - 66, 26, 14)
        detalles_ramas.burbuja(lienzo, rect, (X_GATO - 6, Y_PISO - 36))
        for i in range(puntos):
            pygame.draw.rect(lienzo, detalles_ramas.COLOR_TINTA, (rect.right - 7 - i * 6, rect.centery - 1, 2, 2))

    if tiempo % 4 < 2.5:
        partes_ramas.letras_al_reves(lienzo, "?", X_CORALINE + 2, Y_PISO - 110, (250, 240, 220), 2)

    mostrar(ventana, lienzo)
