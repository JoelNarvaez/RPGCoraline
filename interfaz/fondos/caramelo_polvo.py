"""FONDO DIBUJADO CON CODIGO: LAS VECINAS DE ABAJO Y UN CARAMELO QUE SABE A POLVO.

La sala de las actrices (sala_ramas.py), sin la mesita: la senorita Spink,
rodeada de sus perros escoceses viejos, le ofrece a Coraline un caramelo duro
envuelto en celofan; del caramelo sale una nubecita de polvo. Detras, la
senorita Forcible la saluda: "¡HOLA, CAROLINE!". Se usa en cap01_r08.

Lo que se mueve: el polvo que sale del caramelo, el brillo del celofan, el
saludo que aparece, los perros y los parpadeos.
"""

import math

import pygame

from interfaz.fondos.pintura import capa_vacia, pegar_con_contorno, mostrar
from interfaz.fondos import personajes
from interfaz.fondos import partes_ramas
from interfaz.fondos import sala_ramas

Y_PISO = sala_ramas.Y_PISO
CARAMELO = personajes.mano_spink(sala_ramas.X_SPINK, "dar")
PERROS = [(470, 0.0), (556, 1.2), (630, 2.1)]

CAPAS = {}


def dibujar_caramelo(lienzo: pygame.Surface, tiempo: float) -> None:

    """CARAMELO ROJO CON RAYAS EN SU CELOFAN TORCIDO A LOS LADOS."""

    x, y = CARAMELO[0] - 2, CARAMELO[1] - 4
    capa = capa_vacia()
    pygame.draw.polygon(capa, (240, 230, 220), [(x - 9, y - 3), (x - 4, y), (x - 9, y + 3)])
    pygame.draw.polygon(capa, (240, 230, 220), [(x + 9, y - 3), (x + 4, y), (x + 9, y + 3)])
    pygame.draw.ellipse(capa, (200, 50, 60), (x - 5, y - 3, 10, 7))
    pygame.draw.line(capa, (250, 230, 230), (x - 2, y - 2), (x + 1, y + 2))
    pegar_con_contorno(lienzo, capa)

    if math.sin(tiempo * 3) > 0.6:
        lienzo.set_at((x - 2, y - 2), (255, 255, 255))


def dibujar_polvo(lienzo: pygame.Surface, tiempo: float) -> None:

    """MOTITAS GRISES QUE SUBEN DEL CARAMELO (SABE UN POCO A POLVO)."""

    for i in range(7):
        fase = (tiempo * 0.5 + i / 7) % 1
        x = CARAMELO[0] - 2 + int(math.sin(fase * 7 + i) * 5)
        y = CARAMELO[1] - 8 - int(fase * 26)
        color = (170, 160, 150) if i % 2 else (200, 190, 180)
        if fase < 0.8:
            pygame.draw.rect(lienzo, color, (x, y, 2, 2))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = sala_ramas.crear_sala("dar", "normal", False, False)

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    for x, desfase in PERROS:
        personajes.dibujar_perro(lienzo, x, Y_PISO + 26, tiempo, desfase)

    sala_ramas.ojos(lienzo, tiempo)
    dibujar_caramelo(lienzo, tiempo)
    dibujar_polvo(lienzo, tiempo)

    if tiempo % 6 > 1:
        partes_ramas.globo_con_letras(lienzo, (520, 120), "¡HOLA, CAROLINE!", sala_ramas.boca_forcible(), False, escala=2)

    mostrar(ventana, lienzo)
