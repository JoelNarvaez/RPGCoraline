"""FONDO DIBUJADO CON CODIGO: LA SEGUNDA TAZA SABE IGUAL QUE LA PRIMERA.

La sala de las vecinas (sala_actrices.py). Coraline dejo su taza en la mesita
(todavia echa vapor) y ya va hacia la salida, de espaldas. Las señoritas
Spink y Forcible siguen platicando entre ellas de sus tiempos de teatro
(estrellas y mascaras en sus globos): nadie le pregunta nada.
Se usa en cap05_r12.

Lo que se mueve: el vapor de la taza, los globos de las vecinas que se
turnan y Coraline caminando.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, capa_vacia, pegar_con_contorno, orillas_oscuras, mostrar
from interfaz.fondos import sala_actrices
from interfaz.fondos import personajes
from interfaz.fondos import detalles_ramas

Y_PISO = sala_actrices.Y_PISO
X_MESA = 458
X_CORALINE = 506
X_FORCIBLE = 560
X_SPINK = 614
TAZA = (X_MESA + 30, 244)           # la taza que dejo Coraline, en la orilla de la mesa

CAPAS = {}


def crear_fijo() -> pygame.Surface:

    lienzo = pygame.Surface((ANCHO, ALTO))
    sala_actrices.dibujar_sala(lienzo)

    capa = capa_vacia()
    personajes.dibujar_forcible(capa, X_FORCIBLE, "normal", False)
    pegar_con_contorno(lienzo, capa)

    capa = capa_vacia()
    personajes.dibujar_spink(capa, X_SPINK, "normal")
    pegar_con_contorno(lienzo, capa)

    capa = capa_vacia()
    sala_actrices.dibujar_mesa(capa, X_MESA, True)
    x, y = TAZA
    pygame.draw.ellipse(capa, sala_actrices.COLOR_PORCELANA, (x - 6, y + 4, 14, 4))
    pygame.draw.rect(capa, sala_actrices.COLOR_PORCELANA, (x - 4, y - 3, 9, 8), border_bottom_left_radius=3,
                     border_bottom_right_radius=3)
    pygame.draw.line(capa, (120, 80, 60), (x - 3, y - 2), (x + 3, y - 2))
    pegar_con_contorno(lienzo, capa)

    sala_actrices.dibujar_luces(lienzo)
    orillas_oscuras(lienzo)

    return lienzo


def dibujar_platica(lienzo: pygame.Surface, tiempo: float) -> None:

    """LAS VECINAS SE TURNAN UN GLOBO: UNA ESTRELLA DE TEATRO, LUEGO UNA MASCARA SONRIENTE."""

    turno = int(tiempo / 2) % 2

    if turno == 0:
        rect = pygame.Rect(X_FORCIBLE - 30, 62, 30, 24)
        detalles_ramas.burbuja(lienzo, rect, (X_FORCIBLE - 4, 110))
        cx, cy = rect.center
        puntos = []
        for i in range(10):
            angulo = -math.pi / 2 + i * math.pi / 5
            radio = 8 if i % 2 == 0 else 4
            puntos.append((cx + int(math.cos(angulo) * radio), cy + int(math.sin(angulo) * radio)))
        pygame.draw.polygon(lienzo, (230, 180, 60), puntos)
    else:
        rect = pygame.Rect(X_SPINK - 44, 92, 30, 24)
        detalles_ramas.burbuja(lienzo, rect, (X_SPINK - 10, 136))
        cx, cy = rect.center
        pygame.draw.ellipse(lienzo, (240, 230, 200), (cx - 8, cy - 8, 16, 16))
        pygame.draw.rect(lienzo, (40, 30, 40), (cx - 5, cy - 3, 3, 2))
        pygame.draw.rect(lienzo, (40, 30, 40), (cx + 2, cy - 3, 3, 2))
        pygame.draw.arc(lienzo, (190, 60, 70), (cx - 5, cy - 2, 10, 7), 3.4, 6.0, 2)


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    sala_actrices.dibujar_vapor(lienzo, TAZA[0], TAZA[1] - 4, tiempo)
    personajes.dibujar_ojos_spink(lienzo, X_SPINK, tiempo, False)
    personajes.dibujar_ojos_forcible(lienzo, X_FORCIBLE, tiempo, "normal", False)

    # CORALINE SE VA HACIA LA IZQUIERDA, HACIA LA PUERTA
    rebote = int(abs(math.sin(tiempo * 5)) * 2)
    personajes.dibujar_coraline_chica(lienzo, X_CORALINE, Y_PISO - rebote, False)

    dibujar_platica(lienzo, tiempo)

    mostrar(ventana, lienzo)
