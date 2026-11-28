"""FONDO DIBUJADO CON CODIGO: UN RENGLON, BORRADO, OTRA VEZ.

La sala del estudio lluvioso (estudio_partes.py) de cerca, al doble: el papa
frente al monitor. Coraline lo mira fijamente desde el banco. En la pantalla
el papa escribe un renglon letra por letra, lo borra y lo vuelve a escribir.
Al final voltea con un globo: una olla con signo de pregunta (¿le ayuda a
probar una receta nueva?). Se usa en cap01_r15.

Lo que se mueve (ciclo de 8 s): el renglon que crece, se borra y vuelve a
crecer, el cursor, la lluvia; y el globo de la receta al final.
"""

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, capa_vacia, pegar_con_contorno, mostrar
from interfaz.fondos import estudio_lluvioso
from interfaz.fondos import detalles_ramas
from interfaz.fondos import partes_ramas
from interfaz.fondos import cocina_ramas
from interfaz.fondos import estudio_partes

PANTALLA = estudio_lluvioso.PANTALLA
ACERCAMIENTO = (320, 110)


def dibujar_renglon(lienzo: pygame.Surface, tiempo: float) -> None:

    """EN EL MONITOR: TRES RENGLONES YA ESCRITOS Y UNO QUE CRECE, SE BORRA Y CRECE OTRA VEZ."""

    pygame.draw.rect(lienzo, (190, 220, 226), PANTALLA.inflate(-2, -2))
    for i in range(3):
        pygame.draw.line(lienzo, (60, 120, 140), (PANTALLA.x + 3, PANTALLA.y + 4 + i * 4),
                         (PANTALLA.x + 22 - i * 4, PANTALLA.y + 4 + i * 4))

    fase = tiempo % 8
    if fase < 2.5:
        largo = int(fase / 2.5 * 26)
    elif fase < 3.5:
        largo = int((1 - (fase - 2.5)) * 26)
    elif fase < 6:
        largo = int((fase - 3.5) / 2.5 * 26)
    else:
        largo = 26

    y = PANTALLA.y + 16
    if largo > 0:
        pygame.draw.line(lienzo, (60, 120, 140), (PANTALLA.x + 3, y), (PANTALLA.x + 3 + largo, y))
    if int(tiempo * 3) % 2 == 0:
        pygame.draw.rect(lienzo, (40, 90, 110), (PANTALLA.x + 4 + largo, y - 2, 1, 4))


def dibujar_olla(lienzo: pygame.Surface, x: int, y: int) -> None:

    capa = capa_vacia()
    pygame.draw.rect(capa, (150, 150, 160), (x - 7, y - 2, 12, 8))
    pygame.draw.line(capa, (110, 110, 120), (x - 10, y - 1), (x - 7, y - 1), 2)
    pegar_con_contorno(lienzo, capa)
    detalles_ramas.letras(lienzo, "?", x + 6, y - 6, (200, 60, 80))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = pygame.Surface((ANCHO, ALTO))
    estudio_partes.dibujar_base(lienzo, tiempo, False)
    dibujar_renglon(lienzo, tiempo)

    if tiempo % 8 > 6:
        cocina_ramas.globo_dibujo(lienzo, (560, 150), 20, 16, dibujar_olla, estudio_partes.CABEZA_PAPA)

    mostrar(ventana, partes_ramas.acercar(lienzo, ACERCAMIENTO[0], ACERCAMIENTO[1]))
