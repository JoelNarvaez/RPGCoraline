"""FONDO DIBUJADO CON CODIGO: "TRABAJAMOS PARA ELLA. SOMOS SUS OJOS".

El atico con el hombre de ratas (ratas_partes.py). Coraline le pidio ayuda;
el hombre de ratas se rie y se desarma un poco (se le caen ratas del hombro,
como en hombre_ratas.py). Con muchas voces dice "SOMOS SUS OJOS", y en todo
lo oscuro del atico se prenden pares de ojos rojos que la miran. Se usa en
cap10_r09.

Lo que se mueve: el hombre de ratas que se desarma y se vuelve a armar, los
ojos rojos que se prenden por todos lados (cada vez mas), el globo y la
neblina.
"""

import pygame

from interfaz.fondos.pintura import mostrar
from interfaz.fondos import atico_otro
from interfaz.fondos import hombre_ratas
from interfaz.fondos import partes_ramas
from interfaz.fondos import ratas_partes

Y_PISO = ratas_partes.Y_PISO
X_CORALINE = 380

OJOS = [(30, 250), (120, 280), (210, 240), (300, 270), (420, 150), (470, 120), (560, 230), (612, 196),
        (474, 260), (620, 100), (440, 80), (530, 60), (590, 290), (250, 300), (80, 300)]

CAPAS = {}


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = ratas_partes.crear_base(X_CORALINE)

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    # CADA VEZ SE PRENDEN MAS OJOS (CICLO DE 9 s, IGUAL QUE EL HOMBRE)
    cuantos = 4 + int((tiempo % hombre_ratas.CICLO) / hombre_ratas.CICLO * len(OJOS))
    atico_otro.dibujar_ojos_rojos(lienzo, tiempo, OJOS[:cuantos])

    hombre_ratas.dibujar_hombre(lienzo, tiempo)

    if tiempo % hombre_ratas.CICLO < 5:
        partes_ramas.globo_con_letras(lienzo, (500, 70), "SOMOS SUS OJOS", ratas_partes.CARA_HOMBRE,
                                      False, (220, 210, 230), (60, 30, 50), 2)

    atico_otro.dibujar_neblina(lienzo, tiempo)

    mostrar(ventana, lienzo)
