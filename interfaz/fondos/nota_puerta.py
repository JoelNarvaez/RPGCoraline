"""FONDO DIBUJADO CON CODIGO: "SALIMOS AL CENTRO. VOLVEMOS A LAS SEIS".

El pasillo con la puerta de las vecinas (puerta_vecinas.py), de cerca (al
doble). Coraline toco, pero nadie abre: solo ladran los perros del otro lado
("GUAU" apagados). En la puerta hay una nota con letra elegante que dice
"SALIMOS AL CENTRO" y "VOLVEMOS A LAS 6.", sujeta con una tachuela. Se usa en
cap03_r12.

Lo que se mueve: la nota que se mece con el aire del pasillo, los ladridos
detras de la puerta y la nariz del perro en la rendija.
"""

import math

import pygame

from interfaz.fondos.pintura import capa_vacia, pegar_con_contorno, mostrar
from interfaz.fondos import puerta_vecinas
from interfaz.fondos import detalles_ramas
from interfaz.fondos import partes_ramas

PUERTA = puerta_vecinas.PUERTA
NOTA = pygame.Rect(PUERTA.x + 8, PUERTA.y + 40, 42, 31)
ACERCAMIENTO = (330, 120)

CAPAS = {}


def dibujar_nota(lienzo: pygame.Surface, tiempo: float) -> None:

    mece = math.sin(tiempo * 1.5) * 3
    nota = pygame.Surface((NOTA.width, NOTA.height), pygame.SRCALPHA)
    nota.fill((250, 246, 230))
    pygame.draw.rect(nota, (210, 200, 180), nota.get_rect(), 1)
    detalles_ramas.letras(nota, "SALIMOS AL", 3, 3, (60, 50, 90))
    detalles_ramas.letras(nota, "CENTRO.", 3, 10, (60, 50, 90))
    detalles_ramas.letras(nota, "VOLVEMOS", 3, 17, (60, 50, 90))
    detalles_ramas.letras(nota, "A LAS 6.", 3, 24, (60, 50, 90))
    girada = pygame.transform.rotate(nota, mece)

    capa = capa_vacia()
    capa.blit(girada, (NOTA.centerx - girada.get_width() // 2, NOTA.centery - girada.get_height() // 2))
    pegar_con_contorno(lienzo, capa)
    pygame.draw.circle(lienzo, (200, 40, 50), (NOTA.centerx, NOTA.y + 1), 2)


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = puerta_vecinas.crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()
    puerta_vecinas.dibujar_luz_rendija(lienzo)
    puerta_vecinas.dibujar_nariz(lienzo, tiempo)
    dibujar_nota(lienzo, tiempo)

    if math.sin(tiempo * 4) > 0.2:
        capa = pygame.Surface((30, 8), pygame.SRCALPHA)
        detalles_ramas.letras(capa, "GUAU", 0, 0, (220, 210, 200, 255))
        capa.set_alpha(120)
        lienzo.blit(capa, (PUERTA.right + 4, PUERTA.bottom - 30))

    mostrar(ventana, partes_ramas.acercar(lienzo, ACERCAMIENTO[0], ACERCAMIENTO[1]))
