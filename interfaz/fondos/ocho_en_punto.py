"""FONDO DIBUJADO CON CODIGO: "LOS RATONES LA ESPERAN ESTA NOCHE, A LAS OCHO EN PUNTO".

La escalera de afuera de la casa rosa, en la manana (invitacion_circo.py).
Coraline ya va de salida con su mochila, con prisa: es su primer dia de
clases (rayitas de prisa a sus pies). El anciano del atico, muy serio,
levanta un dedo y en su nube aparece un reloj que marca las ocho en punto
con una luna y un ratoncito con banderita: esta noche. Se usa en cap13_r05.

Lo que se mueve: las manecillas del reloj que llegan a las ocho, el
ratoncito que agita su banderita, las rayitas de prisa de Coraline y los
ratones del barandal.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, COLOR_CONTORNO, capa_vacia, pegar_con_contorno, brillo, orillas_oscuras, mostrar
from interfaz.fondos import personajes
from interfaz.fondos import invitacion_circo
from interfaz.fondos import atico_ratones
from interfaz.fondos import detalles_ramas

Y_PISO = invitacion_circo.Y_PISO
X_CORALINE = 430
NUBE = pygame.Rect(446, 40, 88, 70)

CAPAS = {}


def crear_fijo() -> pygame.Surface:

    lienzo = pygame.Surface((ANCHO, ALTO))
    invitacion_circo.dibujar_pared(lienzo)
    invitacion_circo.dibujar_escalera(lienzo)

    anciano = capa_vacia()
    atico_ratones.dibujar_anciano(anciano)
    lienzo.blit(anciano, (invitacion_circo.CORRIMIENTO, 0))

    # CORALINE DE SALIDA, MIRANDO A LA IZQUIERDA, CON LA MOCHILA EN LA ESPALDA
    capa = capa_vacia()
    mochila = pygame.Rect(X_CORALINE + 8, Y_PISO - 62, 14, 22)
    pygame.draw.rect(capa, (190, 60, 60), mochila, border_radius=4)
    pygame.draw.rect(capa, (150, 40, 44), (mochila.x, mochila.y + 12, mochila.width, 8), border_radius=3)
    pegar_con_contorno(lienzo, capa)
    personajes.dibujar_coraline_chica(lienzo, X_CORALINE, Y_PISO, False)

    brillo(lienzo, (240, 60), 220, (255, 240, 200), 40)
    orillas_oscuras(lienzo)
    return lienzo


def dibujar_nube(lienzo: pygame.Surface, tiempo: float) -> None:

    """EL RELOJ DE LAS OCHO, LA LUNA DE LA NOCHE Y EL RATONCITO CON SU BANDERITA."""

    detalles_ramas.nube(lienzo, NUBE, (invitacion_circo.X_ANCIANO - 30, 70))
    reloj = (NUBE.x + 30, NUBE.centery + 2)
    pygame.draw.circle(lienzo, COLOR_CONTORNO, reloj, 15)
    pygame.draw.circle(lienzo, (246, 240, 226), reloj, 14)
    for i in range(12):
        angulo = i * math.pi / 6
        lienzo.set_at((reloj[0] + int(math.cos(angulo) * 11), reloj[1] + int(math.sin(angulo) * 11)), (80, 60, 60))

    # LA MANECILLA CORTA LLEGA A LAS OCHO (UN POCO ANTES DE LAS NUEVE)
    llega = min(1.0, (tiempo % 4) / 2.5)
    hora = -math.pi / 2 + (8 * llega) * math.pi / 6
    pygame.draw.line(lienzo, COLOR_CONTORNO, reloj, (reloj[0] + int(math.cos(hora) * 7), reloj[1] + int(math.sin(hora) * 7)), 2)
    pygame.draw.line(lienzo, COLOR_CONTORNO, reloj, (reloj[0], reloj[1] - 11), 1)

    # LA LUNA
    luna = (NUBE.right - 22, NUBE.y + 20)
    pygame.draw.circle(lienzo, (240, 220, 140), luna, 7)
    pygame.draw.circle(lienzo, (246, 242, 236), (luna[0] + 4, luna[1] - 2), 6)

    # EL RATONCITO CON BANDERITA
    x, y = NUBE.right - 24, NUBE.bottom - 18
    pygame.draw.ellipse(lienzo, (120, 110, 110), (x - 6, y - 4, 12, 7))
    pygame.draw.circle(lienzo, (120, 110, 110), (x + 6, y - 3), 3)
    pygame.draw.circle(lienzo, (230, 160, 170), (x + 5, y - 6), 2)
    pygame.draw.line(lienzo, (80, 60, 50), (x + 2, y - 4), (x + 2, y - 16))
    ondea = int(math.sin(tiempo * 8) * 2)
    pygame.draw.polygon(lienzo, (220, 60, 60), [(x + 2, y - 16), (x + 11 + ondea, y - 14), (x + 2, y - 11)])


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000
    lienzo = CAPAS["fijo"].copy()

    invitacion_circo.dibujar_desfile(lienzo, tiempo)
    invitacion_circo.dibujar_ojos(lienzo, tiempo)
    dibujar_nube(lienzo, tiempo)
    detalles_ramas.lineas_movimiento(lienzo, X_CORALINE + 26, Y_PISO - 40, 36, True, (250, 250, 240))

    mostrar(ventana, lienzo)
