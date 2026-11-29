"""FONDO DIBUJADO CON CODIGO: "ESTA PARECE TIBIA". EL PAPA LEVANTA UNA CANICA A LA LUZ.

El salon de tarde (despertar_sillon.py), un poco mas de cerca. Coraline ya
se levanto del sillon y les enseno las canicas; el papa levanta una al rayo
de sol y la mira a contraluz: la canica brilla calida y le salen ondas de
calor ("parece tibia"). La mama la mira, encantada. Coraline estira la mano
para quitarsela rapido, con una gotita de nervios. Se usa en cap12_r06.

Lo que se mueve: el brillo calido de la canica, las ondas de calor, la mano
de Coraline que se estira, la gotita y las motitas del sol.
"""

import math

import pygame

from interfaz.fondos.pintura import capa_vacia, pegar_con_contorno, mostrar
from interfaz.fondos import personajes
from interfaz.fondos import despertar_sillon
from interfaz.fondos import casa_ramas
from interfaz.fondos import salon_otro_ramas
from interfaz.fondos import detalles_ramas
from interfaz.fondos import partes_ramas

Y_PISO = despertar_sillon.Y_PISO
X_CORALINE = 462
X_MAMA = 514
X_PAPA = 566

CAMARA_X = 196
CAMARA_Y = 104
CAMARA_ANCHO = 390


def dibujar_coraline(lienzo: pygame.Surface, tiempo: float) -> None:

    """CORALINE DE PIE, CON EL BRAZO ESTIRADO HACIA LA CANICA."""

    personajes.dibujar_coraline_chica(lienzo, X_CORALINE, Y_PISO, True)
    estira = int((math.sin(tiempo * 3) + 1) * 3)
    capa = capa_vacia()
    hombro = (X_CORALINE + 6, Y_PISO - 52)
    mano = (X_CORALINE + 22 + estira, Y_PISO - 70 - estira)
    pygame.draw.line(capa, personajes.CORALINE_COLORES["B"], hombro, mano, 5)
    pygame.draw.circle(capa, personajes.CORALINE_COLORES["E"], mano, 3)
    pegar_con_contorno(lienzo, capa)

    gota = (tiempo % 2) / 2
    if gota < 0.7:
        detalles_ramas.gotita(lienzo, X_CORALINE - 12, Y_PISO - 88 + int(gota * 6))


def dibujar_canica(lienzo: pygame.Surface, tiempo: float) -> None:

    """LA CANICA EN LA MANO LEVANTADA DEL PAPA, BRILLANDO CALIDA, CON ONDAS DE CALOR."""

    centro = casa_ramas.mano_papa(X_PAPA, Y_PISO, False, "levanta")
    centro = (centro[0], centro[1] - 6)
    detalles_ramas.luz(lienzo, centro, 30, (255, 200, 120), 90 + int(math.sin(tiempo * 3) * 30))
    salon_otro_ramas.canica(lienzo, centro, 1, tiempo)

    for k in range(3):
        sube = (tiempo * 0.7 + k / 3) % 1
        x = centro[0] - 6 + k * 6
        y = centro[1] - 10 - int(sube * 16)
        puntos = [(x + int(math.sin(sube * 8 + i) * 2), y - i * 3) for i in range(4)]
        pygame.draw.lines(lienzo, (255, 220, 170), False, puntos)


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    capas = casa_ramas.salon_tarde()
    tiempo = pygame.time.get_ticks() / 1000

    salon = capas["atras"].copy()
    salon.blit(capas["frente"], (0, 0))
    personajes.dibujar_mama(salon, X_MAMA, Y_PISO, False, 1)
    casa_ramas.dibujar_papa(salon, X_PAPA, Y_PISO, False, "levanta")
    dibujar_coraline(salon, tiempo)
    salon.blit(capas["rayo"], (0, 0))
    despertar_sillon.dibujar_polvo(salon, tiempo)
    dibujar_canica(salon, tiempo)

    # LA MAMA ENCANTADA: UN CORAZONCITO
    detalles_ramas.corazon(salon, X_MAMA - 26, Y_PISO - 170 + int(math.sin(tiempo * 2) * 2), (236, 110, 130))

    lienzo = detalles_ramas.camara(salon, CAMARA_X, CAMARA_Y, CAMARA_ANCHO)
    partes_ramas.orillas(lienzo)
    mostrar(ventana, lienzo)
