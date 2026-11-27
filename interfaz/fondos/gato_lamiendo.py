"""FONDO DIBUJADO CON CODIGO: "SI ELLA TE DEJA. Y NO TE VA A DEJAR".

En la orilla del fin del mundo (como fin_del_mundo.py), el gato sentado en
el pasto, grande y en primer plano, se lame una pata como si no hubiera
dicho nada importante. En su nube: la puerta pequeña por la que entro
Coraline, cerrada con un boton negro como candado. Coraline lo escucha, mas
atras. Se usa en cap06_r11 ("espejo": true, como cap06_n02).

Lo que se mueve: la pata sube a la boca y baja, la lengüita, la cola y el
boton de la nube que brilla.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, capa_vacia, pegar_con_contorno, orillas_oscuras, mostrar
from interfaz.fondos import fin_del_mundo
from interfaz.fondos import mundo_blanco
from interfaz.fondos import personajes
from interfaz.fondos import detalles_ramas

Y_PISO = mundo_blanco.Y_PISO
X_GATO = 520
X_CORALINE = 604
NUBE = pygame.Rect(436, 60, 96, 70)

CAPAS = {}


def dibujar_puerta_con_boton(lienzo: pygame.Surface) -> None:

    """DENTRO DE LA NUBE: LA PUERTA PEQUEÑA CON SU MARCO Y UN BOTON NEGRO DONDE IRIA LA CERRADURA."""

    puerta = pygame.Rect(NUBE.centerx - 12, NUBE.y + 14, 24, 38)
    pygame.draw.rect(lienzo, (90, 60, 50), puerta.inflate(6, 4))
    pygame.draw.rect(lienzo, (150, 100, 70), puerta)
    pygame.draw.rect(lienzo, (120, 80, 56), puerta.inflate(-8, -12), 1)
    pygame.draw.circle(lienzo, (24, 20, 26), (puerta.right - 6, puerta.centery + 2), 5)
    for dx, dy in [(-1, -1), (1, -1), (-1, 1), (1, 1)]:
        lienzo.set_at((puerta.right - 6 + dx * 2, puerta.centery + 2 + dy * 2), (120, 116, 130))


def crear_fijo() -> pygame.Surface:

    lienzo = pygame.Surface((ANCHO, ALTO))
    mundo_blanco.dibujar_fondo(lienzo)

    capa = capa_vacia()
    fin_del_mundo.dibujar_arbol(capa, 430, 116, 0)
    pegar_con_contorno(lienzo, capa)

    mundo_blanco.blancura(lienzo, 560, True, 80)
    fin_del_mundo.dibujar_arbol(lienzo, 600, 100, 0.7)

    personajes.dibujar_coraline_chica(lienzo, X_CORALINE, Y_PISO - 6, False)

    detalles_ramas.nube(lienzo, NUBE, (X_GATO - 10, Y_PISO - 150))
    dibujar_puerta_con_boton(lienzo)

    orillas_oscuras(lienzo)

    return lienzo


def dibujar_pata(lienzo: pygame.Surface, tiempo: float) -> None:

    """LA PATA DEL GATO SUBE HASTA LA BOCA, SALE LA LENGÜITA ROSA Y VUELVE A BAJAR."""

    subida = (math.sin(tiempo * 2.5) + 1) / 2
    x = X_GATO + 22
    y = Y_PISO - 30 - int(subida * 46)

    pygame.draw.ellipse(lienzo, detalles_ramas.COLOR_CONTORNO, (x - 9, y - 1, 20, 44))
    pygame.draw.ellipse(lienzo, (22, 20, 28), (x - 8, y, 18, 42))
    pygame.draw.ellipse(lienzo, (50, 46, 58), (x - 6, y + 2, 8, 6))

    if subida > 0.75:
        pygame.draw.rect(lienzo, (236, 120, 150), (x - 6, y - 4, 6, 5))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    mundo_blanco.respiro(lienzo, 560, tiempo)
    personajes.dibujar_gato(lienzo, X_GATO, Y_PISO + 40, True, tiempo, 2)
    dibujar_pata(lienzo, tiempo)

    if (tiempo * 0.7) % 1 < 0.25:
        detalles_ramas.luz(lienzo, (NUBE.centerx + 6, NUBE.y + 35), 10, (255, 255, 255), 90)

    mostrar(ventana, lienzo)
