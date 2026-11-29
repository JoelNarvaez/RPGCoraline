"""FONDO DIBUJADO CON CODIGO: POR PRIMERA VEZ EN DIAS, CORALINE SE RIE.

El salon de tarde con el sillon de la abuela (despertar_sillon.py), con la
luz mas dorada que nunca. El papa se hace el ofendido: brazos cruzados,
nariz para arriba, una venita de enojo de caricatura y un "HMF" de humo. La
mama suelta una carcajada ("JA JA") y Coraline tambien se rie desde el
sillon, con una lagrimita de risa. Se usa en cap12_r08.

Lo que se mueve: los "JA" de la mama y de Coraline, el sillon que se
sacude de risa, la venita y el humito del papa y las motitas de sol.
"""

import math

import pygame

from interfaz.fondos.pintura import mostrar
from interfaz.fondos import personajes
from interfaz.fondos import despertar_sillon
from interfaz.fondos import casa_ramas
from interfaz.fondos import detalles_ramas
from interfaz.fondos import partes_ramas

Y_PISO = despertar_sillon.Y_PISO
X_MAMA = 510
X_PAPA = 576

CAPAS = {}


def dibujar_ofendido(lienzo: pygame.Surface, tiempo: float) -> None:

    """LA VENITA QUE LATE Y UN HUMITO QUE LE SALE DE LA NARIZ ("HMF")."""

    cabeza = casa_ramas.cabeza_papa(X_PAPA, Y_PISO)
    if (tiempo % 1.2) < 0.8:
        detalles_ramas.marca_enojo(lienzo, cabeza[0] + 12, cabeza[1] - 14)

    fase = (tiempo % 2) / 2
    capa = pygame.Surface((detalles_ramas.ancho_letras("HMF", 2) + 2, 12), pygame.SRCALPHA)
    detalles_ramas.letras(capa, "HMF", 1, 1, (240, 236, 230, 255), 2)
    capa.set_alpha(int(255 * (1 - fase)))
    lienzo.blit(capa, (cabeza[0] - 40 - int(fase * 8), cabeza[1] - 10 - int(fase * 10)))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    capas = casa_ramas.salon_tarde()
    tiempo = pygame.time.get_ticks() / 1000

    if "dorado" not in CAPAS:
        dorado = pygame.Surface(capas["atras"].get_size(), pygame.SRCALPHA)
        dorado.fill((255, 200, 120, 26))
        CAPAS["dorado"] = dorado

    lienzo = capas["atras"].copy()
    sacude = int(abs(math.sin(tiempo * 10)) * 2)
    detalles_ramas.desplazado(lienzo, lambda capa: casa_ramas.coraline_en_sillon(capa, True), 0, -sacude)
    lienzo.blit(capas["frente"], (0, 0))

    personajes.dibujar_mama(lienzo, X_MAMA, Y_PISO, False, 1)
    casa_ramas.dibujar_papa(lienzo, X_PAPA, Y_PISO, False, "brazos_cruzados")
    lienzo.blit(capas["rayo"], (0, 0))
    lienzo.blit(CAPAS["dorado"], (0, 0))
    despertar_sillon.dibujar_polvo(lienzo, tiempo)

    casa_ramas.golpe_risa(lienzo, X_MAMA - 24, Y_PISO - 162, tiempo)
    casa_ramas.golpe_risa(lienzo, despertar_sillon.X_CORALINE - 26, despertar_sillon.Y_ASIENTO - 90, tiempo, 0.3)
    partes_ramas.lagrimas(lienzo, despertar_sillon.X_CORALINE + 12, despertar_sillon.Y_ASIENTO - 58, tiempo)
    dibujar_ofendido(lienzo, tiempo)

    lienzo.blit(capas["orillas"], (0, 0))
    mostrar(ventana, lienzo)
