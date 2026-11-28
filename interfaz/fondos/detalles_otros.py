"""FONDO DIBUJADO CON CODIGO: "MANANA HABLAREMOS DE LOS DETALLES".

La entrada del otro departamento (despedida_otros.py). La otra madre, muy
pegada a Coraline, le dice que manana hablaran de los
"DETALLES": la palabra sale en su globo y tiembla. A Coraline le da un
escalofrio (rayitas azules). El otro padre asiente, sonriendo igual que
ella. Se usa en cap03_r07.

Lo que se mueve: el globo con la palabra que tiembla, el escalofrio, el
padre que asiente (rayitas de "si") y los botones.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, capa_vacia, pegar_con_contorno, brillo, mostrar
from interfaz.fondos import personajes
from interfaz.fondos import despedida_otros
from interfaz.fondos import sala_actrices
from interfaz.fondos import partes_ramas

X_MADRE = 520
X_PADRE = despedida_otros.X_PADRE
X_CORALINE = 486
Y_PISO = despedida_otros.Y_PISO

CAPAS = {}


def crear_fijo() -> pygame.Surface:

    lienzo = pygame.Surface((ANCHO, ALTO))
    despedida_otros.dibujar_entrada(lienzo)

    capa = capa_vacia()
    personajes.dibujar_otro_padre(capa, X_PADRE, "normal")
    personajes.dibujar_otra_madre(capa, X_MADRE, "normal")
    pegar_con_contorno(lienzo, capa)

    sala_actrices.dibujar_coraline(lienzo, X_CORALINE, True)

    brillo(lienzo, despedida_otros.PUERTA.center, 100, (240, 250, 220), 60)
    partes_ramas.orillas(lienzo)

    return lienzo


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()
    personajes.dibujar_botones(lienzo, personajes.ojos_otro_padre(X_PADRE), tiempo, True)
    personajes.dibujar_botones(lienzo, personajes.ojos_otra_madre(X_MADRE), tiempo, False, True)

    temblor = int(math.sin(tiempo * 25))
    partes_ramas.globo_con_letras(lienzo, (500 + temblor, 104), "DETALLES", (X_MADRE, 158), False,
                                  (240, 226, 214), (130, 40, 50), 2)

    if math.sin(tiempo * 3) > 0:
        for i in range(3):
            y = Y_PISO - 62 + i * 9
            pygame.draw.line(lienzo, (170, 200, 240), (X_CORALINE - 24, y), (X_CORALINE - 28, y + 2))

    if math.sin(tiempo * 4) > 0:
        pygame.draw.line(lienzo, (240, 230, 210), (X_PADRE + 16, 118), (X_PADRE + 18, 126))
        pygame.draw.line(lienzo, (240, 230, 210), (X_PADRE + 20, 116), (X_PADRE + 22, 124))

    mostrar(ventana, lienzo)
