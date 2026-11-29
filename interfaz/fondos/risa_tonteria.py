"""FONDO DIBUJADO CON CODIGO: "¿LA BOLA DE NIEVE? QUE TONTERIA". UNA RISA DEMASIADO FUERTE.

La chimenea grande de bola_nieve.py. La otra madre sigue plantada delante
de la repisa (no se quita de enfrente), pero ahora se rie demasiado fuerte:
se sacude, echa la cabeza hacia atras y de su boca salen ondas y zigzags de
carcajada. Coraline le da la espalda, mira la puerta de ladrillos y piensa:
en su nube, la llave entrando en la cerradura y la puerta abierta. Necesita
que abra la puerta y que se distraiga. Se usa con "espejo" en cap11_r09,
asi que no lleva letras.

Lo que se mueve: la otra madre que se sacude de risa, las ondas y los
zigzags, el fuego, la orillita de la bola y la llave de la nube que gira.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, capa_vacia, pegar_con_contorno, orillas_oscuras, mostrar
from interfaz.fondos import personajes
from interfaz.fondos import salon_otro
from interfaz.fondos import bola_nieve
from interfaz.fondos import madre_delante
from interfaz.fondos import detalles_ramas

Y_PISO = salon_otro.Y_PISO
X_MADRE = 560
X_CORALINE = 420
NUBE = pygame.Rect(412, 104, 72, 58)

CAPAS = {}


def crear_madre() -> pygame.Surface:

    capa = capa_vacia()
    personajes.dibujar_otra_madre(capa, X_MADRE, "normal")

    lienzo = capa_vacia()
    pegar_con_contorno(lienzo, capa)

    return lienzo


def dibujar_risa(lienzo: pygame.Surface, tiempo: float) -> None:

    """ONDAS Y ZIGZAGS QUE SALEN DE LA BOCA HACIA LOS DOS LADOS."""

    boca = (X_MADRE, 158)
    detalles_ramas.ondas(lienzo, (boca[0] - 12, boca[1]), tiempo * 1.6, (250, 230, 236), False, 3, 0.8)
    detalles_ramas.ondas(lienzo, (boca[0] + 12, boca[1]), tiempo * 1.6, (250, 230, 236), True, 3, 0.8)

    for k in range(3):
        fase = (tiempo * 1.4 + k / 3) % 1
        x = boca[0] - 30 - int(fase * 40)
        y = boca[1] - 24 - k * 10 - int(fase * 10)
        color = (250, 236, 240) if fase < 0.6 else (180, 140, 150)
        puntos = [(x + i * 4, y + (2 if i % 2 else -2)) for i in range(4)]
        pygame.draw.lines(lienzo, color, False, puntos, 2)


def dibujar_nube(lienzo: pygame.Surface, tiempo: float) -> None:

    """LO QUE PIENSA CORALINE: LA LLAVE ENTRA EN LA CERRADURA Y LA PUERTA SE ABRE."""

    detalles_ramas.nube(lienzo, NUBE, (X_CORALINE - 4, Y_PISO - 92))

    puerta = pygame.Rect(NUBE.x + 16, NUBE.y + 14, 22, 32)
    abierta = (tiempo % 3) > 1.6
    pygame.draw.rect(lienzo, (40, 20, 22), puerta.inflate(4, 2))
    if abierta:
        pygame.draw.rect(lienzo, (30, 40, 58), puerta)
        pygame.draw.rect(lienzo, (120, 150, 170), (puerta.centerx - 1, puerta.centery - 2, 2, 4))
        pygame.draw.polygon(lienzo, (86, 64, 60), [puerta.topleft, (puerta.x - 7, puerta.y + 3),
                                                   (puerta.x - 7, puerta.bottom + 1), puerta.bottomleft])
    else:
        pygame.draw.rect(lienzo, (86, 64, 60), puerta)
        pygame.draw.circle(lienzo, (190, 170, 110), (puerta.x + 5, puerta.centery), 2)

    # LA LLAVE QUE SE ACERCA A LA CERRADURA
    avance = min(1.0, (tiempo % 3) / 1.4)
    x = NUBE.right - 14 - int(avance * 18)
    y = puerta.centery
    negro = (22, 20, 26)
    pygame.draw.circle(lienzo, negro, (x + 6, y), 3, 1)
    pygame.draw.line(lienzo, negro, (x - 6, y), (x + 3, y), 2)
    pygame.draw.line(lienzo, negro, (x - 5, y), (x - 5, y + 3))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = madre_delante.crear_fijo()
        CAPAS["madre"] = crear_madre()
        orillas = pygame.Surface((ANCHO, ALTO), pygame.SRCALPHA)
        orillas_oscuras(orillas)
        CAPAS["orillas"] = orillas

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()
    bola_nieve.dibujar_fuego(lienzo, tiempo)
    salon_otro.dibujar_bola_nieve(lienzo, bola_nieve.BOLA, bola_nieve.RADIO_BOLA, tiempo)

    # SE SACUDE DE RISA: SUBE Y BAJA RAPIDO Y SE LADEA UN POQUITO
    sacude = int(abs(math.sin(tiempo * 12)) * 3)
    lado = int(math.sin(tiempo * 6) * 2)
    lienzo.blit(CAPAS["madre"], (lado, -sacude))
    personajes.dibujar_botones(lienzo, [(x + lado, y - sacude) for x, y in personajes.ojos_otra_madre(X_MADRE)],
                               tiempo, False, True)
    dibujar_risa(lienzo, tiempo)

    # CORALINE DE ESPALDAS A ELLA, MIRANDO LA PUERTA DE LADRILLOS
    personajes.dibujar_coraline_chica(lienzo, X_CORALINE, Y_PISO, False)
    dibujar_nube(lienzo, tiempo)

    lienzo.blit(CAPAS["orillas"], (0, 0))
    mostrar(ventana, lienzo)
