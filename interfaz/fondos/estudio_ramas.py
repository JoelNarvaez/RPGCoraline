"""PARTES COMPARTIDAS: LAS RAMAS DEL ESTUDIO DEL OTRO PADRE (CAPITULO 6).

Arma el estudio de estudio_otro_padre.py (cuarto, librero, silla, otro padre
y escritorio) con Coraline donde haga falta, para que cada rama le ponga
encima lo suyo. Los nodos que las usan tienen "espejo": true y el diseño
exploracion_derecha, igual que cap06_n03, asi que estas escenas no llevan
letras (saldrian al reves).

Lo de estudio_otro_padre.py no cambio.
"""

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, capa_vacia, pegar_con_contorno, brillo
from interfaz.fondos import estudio_otro_padre
from interfaz.fondos import personajes
from interfaz.fondos import detalles_ramas

Y_PISO = estudio_otro_padre.Y_PISO
X_PADRE = estudio_otro_padre.X_PADRE


def crear_estudio(x_coraline: int, mira_derecha: bool, gris: bool = False) -> pygame.Surface:

    """EL ESTUDIO CON EL OTRO PADRE QUIETO DETRAS DEL ESCRITORIO. gris: EL OTRO PADRE SIN COLOR."""

    lienzo = pygame.Surface((ANCHO, ALTO))
    estudio_otro_padre.dibujar_cuarto(lienzo)

    capa = capa_vacia()
    estudio_otro_padre.dibujar_librero(capa)
    pegar_con_contorno(lienzo, capa)

    capa = capa_vacia()
    estudio_otro_padre.dibujar_silla(capa)
    personajes.dibujar_otro_padre(capa, X_PADRE, "quieto")
    if gris:
        caja = pygame.Rect(X_PADRE - 40, 90, 80, 140)
        pedazo = detalles_ramas.gris(capa.subsurface(caja).copy(), 0.85)
        capa.fill((0, 0, 0, 0), caja)
        capa.blit(pedazo, caja.topleft)
    estudio_otro_padre.dibujar_escritorio(capa)
    pegar_con_contorno(lienzo, capa)

    if x_coraline is not None:
        personajes.dibujar_coraline_chica(lienzo, x_coraline, Y_PISO, mira_derecha)

    brillo(lienzo, estudio_otro_padre.VENTANA.center, 90, (240, 240, 236), 40)

    return lienzo
