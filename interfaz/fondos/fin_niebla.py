"""FONDO DEL FINAL MALO: DONDE TERMINA EL MUNDO."""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, mostrar, brillo, orillas_oscuras, capa_vacia, pegar_con_contorno
from interfaz.fondos import fin_del_mundo
from interfaz.fondos import personajes

Y_PISO = 300
INICIO = 380
FIN = 610
CICLO = 12

CAPAS = {}


def crear_fijo() -> pygame.Surface:

    lienzo = pygame.Surface((ANCHO, ALTO))
    fin_del_mundo.dibujar_cielo_y_pasto(lienzo)
    capa = capa_vacia()
    fin_del_mundo.dibujar_casa(capa)
    pegar_con_contorno(lienzo, capa)
    capa = capa_vacia()
    fin_del_mundo.dibujar_arbol(capa, 180, 118, 0)
    fin_del_mundo.dibujar_arbol(capa, 300, 104, 0.2)
    pegar_con_contorno(lienzo, capa)
    fin_del_mundo.borrar_el_mundo(lienzo)
    fin_del_mundo.dibujar_arbol(lienzo, 410, 110, 0.5)
    fin_del_mundo.dibujar_arbol(lienzo, 560, 96, 0.9)
    brillo(lienzo, (600, 190), 150, (255, 255, 255), 80)
    orillas_oscuras(lienzo)
    return lienzo


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()
        CAPAS["coraline"] = personajes.sprite_coraline_chica(True)

    tiempo = pygame.time.get_ticks() / 1000
    fase = (tiempo % CICLO) / CICLO
    lienzo = CAPAS["fijo"].copy()

    x = int(INICIO + (FIN - INICIO) * fase)

    # HUELLAS QUE SE APAGAN DETRAS DE ELLA
    for paso in range(INICIO, x, 14):
        alfa = max(0, 140 - (x - paso) * 2)
        if alfa > 0:
            huella = pygame.Surface((4, 2), pygame.SRCALPHA)
            huella.fill((60, 70, 60, alfa))
            lienzo.blit(huella, (paso, Y_PISO + 2 + (paso // 14) % 2 * 3))

    # CORALINE CAMINA (UN BRINQUITO POR PASO) Y SE VA BORRANDO EN LO BLANCO
    sprite = CAPAS["coraline"].copy()
    sprite.set_alpha(int(255 * max(0.0, 1 - fase * 1.1)))
    brinco = int(abs(math.sin(tiempo * 5)) * 2)
    lienzo.blit(sprite, (x - sprite.get_width() // 2, Y_PISO - sprite.get_height() - brinco))

    mostrar(ventana, lienzo)
