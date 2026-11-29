"""FONDO DIBUJADO CON CODIGO: EL SOL BAJA Y LOS NINOS SE VUELVEN TRANSPARENTES.

El prado del sueno (picnic_prado.py) al atardecer: el cielo naranja y
morado, el sol grande y bajo, las sombras largas. Los tres ninos se van
haciendo transparentes mientras flotan hacia arriba y se despiden: "TEN
CUIDADO". Coraline, junto al mantel, les dice adios con la mano. Se usa en
cap12_r13.

Lo que se mueve (ciclo de 8 s): los ninos que suben y se borran poco a
poco, la mano de Coraline que se agita, el sol que late y los petalos.
"""

import math

import pygame

from interfaz.fondos.pintura import capa_vacia, pegar_con_contorno, mostrar
from interfaz.fondos import personajes
from interfaz.fondos import picnic_prado
from interfaz.fondos import casa_ramas
from interfaz.fondos import detalles_ramas
from interfaz.fondos import partes_ramas

Y_PISO = picnic_prado.Y_PISO
X_CORALINE = 450
CICLO = 8.0


def dibujar_coraline(lienzo: pygame.Surface, tiempo: float) -> None:

    """CORALINE DE ESPALDAS A LA ORILLA, AGITANDO LA MANO PARA DECIR ADIOS."""

    personajes.dibujar_coraline_chica(lienzo, X_CORALINE, Y_PISO + 4, True)
    capa = capa_vacia()
    hombro = (X_CORALINE + 6, Y_PISO - 48)
    agita = math.sin(tiempo * 6) * 0.4
    mano = (hombro[0] + 10 + int(math.sin(agita) * 8), hombro[1] - 22 + int(abs(agita) * 4))
    pygame.draw.line(capa, personajes.CORALINE_COLORES["B"], hombro, mano, 5)
    pygame.draw.circle(capa, personajes.CORALINE_COLORES["E"], mano, 3)
    pegar_con_contorno(lienzo, capa)


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    tiempo = pygame.time.get_ticks() / 1000
    fase = (tiempo % CICLO) / CICLO

    lienzo = casa_ramas.prado(True)
    detalles_ramas.luz(lienzo, (560, 170), 70, (255, 170, 110), 120 + int(math.sin(tiempo) * 20))
    pygame.draw.circle(lienzo, (255, 200, 140), (560, 170), 18)

    alfa = int(230 * (1 - fase))
    sube = int(fase * 60)
    for quien, x, y in [("capa", 510, Y_PISO - 100), ("cofia", 556, Y_PISO - 96), ("pequeno", 600, Y_PISO - 108)]:
        casa_ramas.nino(lienzo, quien, x + int(fase * 10), y - sube, tiempo, max(alfa, 0))

    if fase < 0.6:
        partes_ramas.globo_con_letras(lienzo, (540, 150 - sube), "TEN CUIDADO", (556, 180 - sube), False, escala=2)

    dibujar_coraline(lienzo, tiempo)
    picnic_prado.dibujar_petalos(lienzo, tiempo)

    mostrar(ventana, lienzo)
