"""FONDO DIBUJADO CON CODIGO: CORALINE NO SE ATREVE Y EL GATO SE VA SOLO HACIA LA NADA.

El fin del mundo de fin_del_mundo.py, pero Coraline se quedo atras, en la
orilla del jardin, donde todavia hay pasto. El gato camina solo hacia la
blancura y se va borrando poco a poco hasta desaparecer. Se usa en cap06_r02
("espejo": true, como cap06_n02).

Lo que se mueve: el gato avanza y se hace transparente (ciclo de 7 s), la
blancura respira y unas motitas de pasto se deshacen.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, capa_vacia, pegar_con_contorno, brillo, orillas_oscuras, mostrar
from interfaz.fondos import fin_del_mundo
from interfaz.fondos import mundo_blanco
from interfaz.fondos import personajes
from interfaz.fondos import detalles_ramas

Y_PISO = mundo_blanco.Y_PISO
X_CORALINE = 424
INICIO_BLANCO = 450

CAPAS = {}


def crear_fijo() -> pygame.Surface:

    lienzo = pygame.Surface((ANCHO, ALTO))
    mundo_blanco.dibujar_fondo(lienzo)

    capa = capa_vacia()
    fin_del_mundo.dibujar_casa(capa)
    fin_del_mundo.dibujar_arbol(capa, 200, 118, 0)
    fin_del_mundo.dibujar_arbol(capa, 330, 104, 0.1)
    pegar_con_contorno(lienzo, capa)

    mundo_blanco.blancura(lienzo, INICIO_BLANCO, True, 160)
    fin_del_mundo.dibujar_arbol(lienzo, 520, 110, 0.6)
    fin_del_mundo.dibujar_arbol(lienzo, 610, 96, 0.9)

    personajes.dibujar_coraline_chica(lienzo, X_CORALINE, Y_PISO, True)

    brillo(lienzo, (600, 180), 140, (255, 255, 255), 70)
    orillas_oscuras(lienzo)

    return lienzo


def dibujar_gato(lienzo: pygame.Surface, tiempo: float) -> None:

    """EL GATO CAMINA HACIA LA BLANCURA Y SE BORRA (SE QUEDA INVISIBLE UN RATO AL FINAL)."""

    fase = (tiempo % 7) / 5

    if fase > 1:
        return

    x = int(470 + fase * 140)
    paso = int(abs(math.sin(tiempo * 6)) * 2)

    sprite = personajes.sprite_gato(True).copy()
    sprite.set_alpha(int(255 * (1 - fase) ** 1.2))

    lienzo.blit(sprite, (x - sprite.get_width() // 2, Y_PISO + 2 - paso - sprite.get_height()))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    mundo_blanco.respiro(lienzo, INICIO_BLANCO, tiempo)
    dibujar_gato(lienzo, tiempo)

    if tiempo % 3 < 2:
        detalles_ramas.gotita(lienzo, X_CORALINE - 12, Y_PISO - 84)

    mostrar(ventana, lienzo)
