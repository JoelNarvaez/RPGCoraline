"""FONDO DIBUJADO CON CODIGO: EN LA COCINA, POR LA PIEDRA, NADA BRILLA."""

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, mostrar
from interfaz.fondos import otra_cocina
from interfaz.fondos import desayuno_otra_madre
from interfaz.fondos import detalles_ramas
from interfaz.fondos import cocina_ramas

ZONA = pygame.Rect(320, 70, ANCHO // 2, ALTO // 2)
PUNTOS = [(392, 300), (470, 150), (540, 210), (600, 290)]       # mesa, ventana, ollas, alacena (ya agrandados)

CAPAS = {}


def cocina_bonita(lienzo: pygame.Surface) -> None:

    otra_cocina.dibujar_cocina(lienzo)
    desayuno_otra_madre.dibujar_mesa_desayuno(lienzo)


def cocina_de_verdad(lienzo: pygame.Surface) -> None:

    """LA MISMA COCINA, PERO VIEJA: POLVO, TELARANAS EN LAS ESQUINAS Y LA COMIDA ECHADA A PERDER."""

    cocina_bonita(lienzo)
    cocina_ramas.telaranas_y_polvo(lienzo, pygame.Rect(320, 70, 320, 180))
    detalles_ramas.oscurecer(lienzo, (30, 30, 30, 60))
    for x, y in [(430, 100), (560, 60), (600, 180), (470, 210)]:
        pygame.draw.ellipse(lienzo, (70, 70, 60), (x, y, 18, 8))           # manchas de humedad


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "afuera" not in CAPAS:
        CAPAS.update(cocina_ramas.preparar_vista(ZONA, cocina_bonita, cocina_de_verdad))

    tiempo = pygame.time.get_ticks() / 1000
    centro = cocina_ramas.recorrido(PUNTOS, tiempo, 2.5)

    lienzo = cocina_ramas.pegar_vista(CAPAS, centro)

    # ALGO RUEDA EN EL OTRO CUARTO: ONDAS QUE ENTRAN POR LA ORILLA DERECHA
    if tiempo % 6 > 4:
        detalles_ramas.ondas(lienzo, (ANCHO - 4, 250), tiempo * 2, (250, 240, 210), False, 3, 0.8)
        detalles_ramas.marca_sorpresa(lienzo, ANCHO - 40, 214)

    mostrar(ventana, lienzo)
