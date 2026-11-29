"""FONDO DIBUJADO CON CODIGO: "¡GATO!". EL GATO VUELA CON LAS UNAS POR DELANTE.

Acercamiento a la parte de arriba del salon de la otra madre
(puerta_pasillo.py): la cara de la otra madre, el espejo ovalado y la repisa.
Desde abajo, Coraline grita "¡GATO!" (su globo sale de la orilla de la
pantalla) y el gato ya va en el aire, estirado, con las unas por delante,
directo a la cara de la otra madre. Ella abre los brazos de sorpresa. Se
usa en cap11_r12.

Lo que se mueve (ciclo de 1.8 s): el gato que cruza volando con sus rayas
de velocidad, las rayitas de sorpresa, los botones, el fuego y el globo
que tiembla.
"""

import math

import pygame

from interfaz.fondos.pintura import capa_vacia, pegar_con_contorno, mostrar
from interfaz.fondos import personajes
from interfaz.fondos import salon_otro
from interfaz.fondos import salon_otro_ramas
from interfaz.fondos import detalles_ramas
from interfaz.fondos import partes_ramas

X_MADRE = 566

CAMARA_X = 330
CAMARA_Y = 92
CAMARA_ANCHO = 300
ESCALA = 640 / CAMARA_ANCHO

CICLO = 1.8

CAPAS = {}


def en_pantalla(punto: tuple) -> tuple:

    return (int((punto[0] - CAMARA_X) * ESCALA), int((punto[1] - CAMARA_Y) * ESCALA))


def crear_fijo() -> pygame.Surface:

    salon = salon_otro_ramas.salon("pasillo")
    salon_otro.dibujar_bola_en_repisa(salon, 0)           # QUEDA DETRAS DE LA OTRA MADRE

    capa = capa_vacia()
    personajes.dibujar_otra_madre(capa, X_MADRE, "brazos_abiertos")
    pegar_con_contorno(salon, capa)

    return salon


def dibujar_gato(lienzo: pygame.Surface, tiempo: float) -> None:

    """EL GATO SUBE DESDE ABAJO A LA IZQUIERDA HASTA LA CARA DE LA OTRA MADRE."""

    fase = (tiempo % CICLO) / CICLO
    inicio = (400, 380)
    fin = en_pantalla((X_MADRE - 16, 150))
    avance = min(1.0, fase / 0.8)
    x = int(inicio[0] + (fin[0] - inicio[0]) * avance)
    y = int(inicio[1] + (fin[1] - inicio[1]) * avance)

    for k in range(5):
        atras = 0.08 * (k + 1)
        if avance - atras < 0:
            continue
        rx = int(inicio[0] + (fin[0] - inicio[0]) * (avance - atras))
        ry = int(inicio[1] + (fin[1] - inicio[1]) * (avance - atras))
        pygame.draw.line(lienzo, (236, 232, 240), (rx - 16, ry + 4 + k * 3), (rx - 4, ry + k * 3), 2)

    capa = pygame.Surface((180, 120), pygame.SRCALPHA)
    salon_otro_ramas.gato_volando(capa, (90, 60), True, tiempo, 2)
    capa = pygame.transform.rotate(capa, 28)
    lienzo.blit(capa, (x - capa.get_width() // 2, y - capa.get_height() // 2))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    salon = CAPAS["fijo"].copy()
    salon_otro.dibujar_fuego(salon, tiempo)
    personajes.dibujar_botones(salon, personajes.ojos_otra_madre(X_MADRE), tiempo, False, True)

    lienzo = detalles_ramas.camara(salon, CAMARA_X, CAMARA_Y, CAMARA_ANCHO)

    cabeza = en_pantalla((X_MADRE, 118))
    detalles_ramas.marca_sorpresa(lienzo, cabeza[0], cabeza[1] + 2)
    dibujar_gato(lienzo, tiempo)

    tiembla = int(math.sin(tiempo * 30) * 2)
    partes_ramas.globo_con_letras(lienzo, (470 + tiembla, 300), "¡GATO!", (430, 350), False, escala=3)

    partes_ramas.orillas(lienzo)
    mostrar(ventana, lienzo)
