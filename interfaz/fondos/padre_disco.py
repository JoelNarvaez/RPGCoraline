"""FONDO DIBUJADO CON CODIGO: "MIRA DONDE ELLA NO MIRA".

El estudio del otro padre (estudio_ramas.py). Su voz suena como un disco
rayado: en su globo da vueltas un disco negro que brinca (rayitas en
zigzag). Luego, muy rapido, el globo cambia: un ojo cerrado y una flecha que
apunta a un rincon oscuro, donde ella no mira. Despues se calla. Coraline lo
escucha de cerca. Se usa en cap06_r12 ("espejo": true, como cap06_n03).

Lo que se mueve: el disco gira y salta, el globo cambia de dibujo (ciclo de
6 s), el rincon oscuro tiene un brillito y la lampara titila.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, orillas_oscuras, mostrar
from interfaz.fondos import estudio_otro_padre
from interfaz.fondos import estudio_ramas
from interfaz.fondos import personajes
from interfaz.fondos import detalles_ramas

X_PADRE = estudio_ramas.X_PADRE
X_CORALINE = 488
GLOBO = pygame.Rect(470, 54, 64, 44)
RINCON = (414, 296)                 # el rincon oscuro, junto al librero

CAPAS = {}


def crear_fijo() -> pygame.Surface:

    lienzo = estudio_ramas.crear_estudio(X_CORALINE, True)

    # EL RINCON DONDE ELLA NO MIRA: UNA SOMBRA MAS OSCURA EN LA ESQUINA DEL PISO
    sombra = pygame.Surface((ANCHO, ALTO), pygame.SRCALPHA)
    pygame.draw.ellipse(sombra, (0, 0, 0, 120), (RINCON[0] - 20, RINCON[1] - 30, 60, 44))
    lienzo.blit(sombra, (0, 0))

    orillas_oscuras(lienzo)

    return lienzo


def dibujar_disco(lienzo: pygame.Surface, tiempo: float) -> None:

    """UN DISCO NEGRO CON ETIQUETA ROJA QUE GIRA Y SE ATORA (BRINCA)."""

    salto = 2 if (tiempo * 3) % 1 < 0.2 else 0
    cx, cy = GLOBO.centerx, GLOBO.centery - salto

    pygame.draw.circle(lienzo, (24, 22, 28), (cx, cy), 15)
    pygame.draw.circle(lienzo, (60, 56, 66), (cx, cy), 11, 1)
    pygame.draw.circle(lienzo, (200, 50, 60), (cx, cy), 5)
    pygame.draw.circle(lienzo, (240, 230, 220), (cx, cy), 1)

    angulo = tiempo * 6
    pygame.draw.line(lienzo, (150, 146, 160), (cx + int(math.cos(angulo) * 6), cy + int(math.sin(angulo) * 6)),
                     (cx + int(math.cos(angulo) * 13), cy + int(math.sin(angulo) * 13)), 2)

    if salto:
        for lado in (-1, 1):
            puntos = [(cx + lado * (18 + i * 3), cy - 6 + (i % 2) * 6) for i in range(4)]
            pygame.draw.lines(lienzo, (200, 60, 70), False, puntos, 1)


def dibujar_ojo(lienzo: pygame.Surface, tiempo: float) -> None:

    """UN OJO CERRADO Y UNA FLECHA QUE APUNTA HACIA ABAJO, AL RINCON."""

    cx, cy = GLOBO.centerx - 10, GLOBO.centery
    pygame.draw.arc(lienzo, (40, 36, 50), (cx - 10, cy - 6, 20, 12), 3.4, 6.0, 2)
    for i in range(3):
        pygame.draw.line(lienzo, (40, 36, 50), (cx - 6 + i * 6, cy + 3), (cx - 7 + i * 6, cy + 6))

    pygame.draw.line(lienzo, (200, 60, 70), (cx + 16, cy - 8), (cx + 22, cy + 10), 2)
    pygame.draw.polygon(lienzo, (200, 60, 70), [(cx + 17, cy + 8), (cx + 26, cy + 8), (cx + 23, cy + 16)])


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    estudio_otro_padre.dibujar_lampara(lienzo, tiempo)
    personajes.dibujar_botones(lienzo, personajes.ojos_otro_padre(X_PADRE), tiempo, True)

    fase = tiempo % 6

    if fase < 5:
        detalles_ramas.burbuja(lienzo, GLOBO, (X_PADRE - 8, 142))
        if fase < 3.4:
            dibujar_disco(lienzo, tiempo)
        else:
            dibujar_ojo(lienzo, tiempo)
            detalles_ramas.luz(lienzo, RINCON, 16, (200, 200, 255), 50)

    mostrar(ventana, lienzo)
