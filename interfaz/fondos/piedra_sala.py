"""FONDO DIBUJADO CON CODIGO: LA SALA DE LAS ACTRICES VISTA POR LA PIEDRA.

Se ve desde los ojos de Coraline, como en vista_piedra.py: la sala de
sala_actrices.py de cerca (agrandada x2), con las dos vecinas viejitas.
Coraline acaba de recibir la piedra y se la lleva al ojo. Por el agujero la
sala se ve gris, como una foto vieja, y en lugar de las senoritas Spink y
Forcible se ven las muchachas que fueron, como en sus carteles (las vecinas
jovenes de personajes.py). Se usa en cap02_r05.

Lo que se mueve: la piedra pasa despacio de una vecina a la otra, con un
temblorcito de la mano.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO
from interfaz.fondos.pintura import capa_vacia, pegar_con_contorno
from interfaz.fondos.pintura import orillas_oscuras, mostrar
from interfaz.fondos import sala_actrices
from interfaz.fondos import te_actrices
from interfaz.fondos import personajes
from interfaz.fondos import piedra
from interfaz.fondos import vista_piedra

ZONA = pygame.Rect(300, 128, ANCHO // 2, ALTO // 2)      # el pedazo de la sala que se agranda x2
RADIO_AGUJERO = vista_piedra.RADIO_AGUJERO
BORDE_PIEDRA = vista_piedra.BORDE_PIEDRA

# DONDE QUEDA LA CARA DE CADA VECINA YA AGRANDADA (LA PIEDRA VA DE UNA A OTRA)
CARA_FORCIBLE = ((te_actrices.X_FORCIBLE - ZONA.x) * 2, 150)
CARA_SPINK = ((te_actrices.X_SPINK - ZONA.x) * 2, 176)

COLOR_FOTO = (196, 184, 160)       # tinte de foto vieja de lo que se ve por la piedra

CAPAS = {}


def sala_con(vecinas: str) -> pygame.Surface:

    """LA SALA CON LA MESITA Y LAS VECINAS: "viejas" (COMO SON) O "jovenes" (COMO FUERON)."""

    sala = pygame.Surface((ANCHO, ALTO))
    sala_actrices.dibujar_sala(sala)

    capa = capa_vacia()

    if vecinas == "viejas":
        personajes.dibujar_spink(capa, te_actrices.X_SPINK, "normal")
        personajes.dibujar_forcible(capa, te_actrices.X_FORCIBLE, "normal", False)
    else:
        personajes.dibujar_spink_joven(capa, te_actrices.X_SPINK, sala_actrices.Y_PISO)
        personajes.dibujar_forcible_joven(capa, te_actrices.X_FORCIBLE, sala_actrices.Y_PISO)

    pegar_con_contorno(sala, capa)

    capa = capa_vacia()
    sala_actrices.dibujar_mesa(capa, te_actrices.X_MESA, True)
    pegar_con_contorno(sala, capa)

    sala_actrices.dibujar_luces(sala)

    return pygame.transform.scale(sala.subsurface(ZONA), (ANCHO, ALTO))


def crear_capas() -> None:

    """AFUERA DE LA PIEDRA: LA SALA DE AHORA, EN LA SOMBRA. POR EL AGUJERO: LA SALA DE ANTES, EN SEPIA."""

    afuera = sala_con("viejas")
    tinte = pygame.Surface((ANCHO, ALTO))
    tinte.fill((176, 160, 170))
    afuera.blit(tinte, (0, 0), special_flags=pygame.BLEND_MULT)
    orillas_oscuras(afuera)
    CAPAS["afuera"] = afuera

    antes = pygame.transform.grayscale(sala_con("jovenes"))
    tinte.fill(COLOR_FOTO)
    antes.blit(tinte, (0, 0), special_flags=pygame.BLEND_MULT)
    CAPAS["antes"] = antes

    mascara = pygame.Surface((RADIO_AGUJERO * 2, RADIO_AGUJERO * 2), pygame.SRCALPHA)
    pygame.draw.circle(mascara, (255, 255, 255, 255), (RADIO_AGUJERO, RADIO_AGUJERO), RADIO_AGUJERO)
    CAPAS["mascara"] = mascara


def centro_de_la_piedra(tiempo: float) -> tuple:

    """LA PIEDRA VA Y VIENE ENTRE LAS DOS CARAS (CICLO DE 8 SEGUNDOS) Y SE DETIENE EN CADA UNA."""

    ida = (math.sin(tiempo * math.pi / 4) + 1) / 2
    ida = min(1.0, max(0.0, (ida - 0.2) / 0.6))
    suave = ida * ida * (3 - 2 * ida)

    x = CARA_FORCIBLE[0] + (CARA_SPINK[0] - CARA_FORCIBLE[0]) * suave
    y = CARA_FORCIBLE[1] + (CARA_SPINK[1] - CARA_FORCIBLE[1]) * suave

    return (int(x + math.sin(tiempo * 7) * 1.2), int(y + math.cos(tiempo * 5) * 1.2))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "afuera" not in CAPAS:
        crear_capas()

    tiempo = pygame.time.get_ticks() / 1000
    centro = centro_de_la_piedra(tiempo)

    lienzo = CAPAS["afuera"].copy()

    vista = pygame.Surface((RADIO_AGUJERO * 2, RADIO_AGUJERO * 2), pygame.SRCALPHA)
    vista.blit(CAPAS["antes"], (RADIO_AGUJERO - centro[0], RADIO_AGUJERO - centro[1]))
    vista.blit(CAPAS["mascara"], (0, 0), special_flags=pygame.BLEND_RGBA_MULT)
    lienzo.blit(vista, (centro[0] - RADIO_AGUJERO, centro[1] - RADIO_AGUJERO))

    piedra.dibujar_piedra(lienzo, centro[0], centro[1], RADIO_AGUJERO, BORDE_PIEDRA, 0)
    vista_piedra.dibujar_mano(lienzo, centro)

    mostrar(ventana, lienzo)
