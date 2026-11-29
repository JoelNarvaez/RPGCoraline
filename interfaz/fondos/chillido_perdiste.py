"""FONDO DIBUJADO CON CODIGO: "¡PERDISTE!". LA OTRA MADRE SE LANZA CON UN CHILLIDO.

El pasillo frio (aranazo_huida.py). Coraline, sin dejar de correr, le grita
"¡PERDISTE!" por encima del hombro. La otra madre, altisima y flaca como
insecto, ya salio de la puerta y se lanza tras ella con los brazos
estirados y los dedos abiertos; su chillido llena el pasillo con zigzags que
hacen temblar todo. Se usa en cap11_r14.

Lo que se mueve: la otra madre que se estira hacia Coraline, el chillido
(zigzags y temblor de pantalla), Coraline corriendo con la bola de nieve y
el pelo de la otra madre.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, capa_vacia, pegar_con_contorno, mezclar, orillas_oscuras, mostrar
from interfaz.fondos import aranazo_huida
from interfaz.fondos import salon_otro_ramas
from interfaz.fondos import detalles_ramas
from interfaz.fondos import partes_ramas

Y_PISO = aranazo_huida.Y_PISO
X_CORALINE = 456
X_MADRE = 572

CAPAS = {}


def crear_fijo() -> pygame.Surface:

    lienzo = pygame.Surface((ANCHO, ALTO))
    aranazo_huida.dibujar_pasillo(lienzo)
    aranazo_huida.dibujar_puerta(lienzo)
    detalles_ramas.oscurecer(lienzo, (10, 10, 30, 70))

    return lienzo


def dibujar_chillido(lienzo: pygame.Surface, tiempo: float) -> None:

    """ZIGZAGS QUE SALEN DE LA BOCA EN ABANICO Y SE ABREN HACIA CORALINE."""

    boca = (X_MADRE - 8, Y_PISO - 250 + 28)
    for k in range(5):
        fase = (tiempo * 2 + k / 5) % 1
        angulo = math.pi + (k - 2) * 0.22
        distancia = 16 + fase * 120
        x = boca[0] + int(math.cos(angulo) * distancia)
        y = boca[1] + int(math.sin(angulo) * distancia * 0.6)
        color = mezclar((250, 210, 220), aranazo_huida.COLOR_PARED, fase)
        puntos = [(x + i * 5, y + (4 if i % 2 else -4)) for i in range(5)]
        pygame.draw.lines(lienzo, color, False, puntos, 2)


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    # SE LANZA: LOS BRAZOS SE ESTIRAN Y SE ENCOGEN, CADA VEZ MAS CERCA
    estira = 0.75 + math.sin(tiempo * 4) * 0.25
    salon_otro_ramas.otra_madre_insecto(lienzo, X_MADRE, Y_PISO, 250, tiempo, True, estira)
    dibujar_chillido(lienzo, tiempo)

    detalles_ramas.coraline_corre(lienzo, X_CORALINE, Y_PISO, False, tiempo)

    partes_ramas.globo_con_letras(lienzo, (X_CORALINE + 6, Y_PISO - 116), "¡PERDISTE!", (X_CORALINE + 10, Y_PISO - 94),
                                  False, escala=2)

    partes_ramas.orillas(lienzo)

    # EL CHILLIDO HACE TEMBLAR TODO
    temblor = int(math.sin(tiempo * 60) * 2) if (tiempo % 1.0) < 0.35 else 0
    if temblor:
        movido = lienzo.copy()
        lienzo.fill((0, 0, 0))
        lienzo.blit(movido, (temblor, 0))

    mostrar(ventana, lienzo)
