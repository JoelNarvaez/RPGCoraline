"""FONDO DIBUJADO CON CODIGO: EL GATO DA LA VUELTA AL MUNDO EN CINCO MINUTOS.

Una isla de mundo en medio de la blancura: el pasto, dos arboles y la casa
rosa completa (vista desde atras, chiquita). Todo lo demas es blanco. Una
linea punteada le da la vuelta a la casa: por ahi se fue el gato... y ahora
aparece asomandose por la otra esquina. Coraline lo mira, sorprendida.
Se usa en cap06_r10 ("espejo": true, como cap06_n02).

Lo que se mueve: un puntito recorre la vuelta, el gato se asoma y se
esconde, y las rayitas de sorpresa de Coraline.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, capa_vacia, pegar_con_contorno, brillo, orillas_oscuras, mostrar
from interfaz.fondos import fin_del_mundo
from interfaz.fondos import mundo_blanco
from interfaz.fondos import personajes
from interfaz.fondos import detalles_ramas

Y_PISO = mundo_blanco.Y_PISO
X_CASA = 446
ANCHO_CASA = 96
X_CORALINE = 596
VUELTA = pygame.Rect(X_CASA - 30, Y_PISO - 150, ANCHO_CASA + 60, 170)

CAPAS = {}


def crear_fijo() -> pygame.Surface:

    lienzo = pygame.Surface((ANCHO, ALTO))
    mundo_blanco.dibujar_fondo(lienzo)

    capa = capa_vacia()
    fin_del_mundo.dibujar_arbol(capa, X_CASA - 24, 104, 0)
    casa = mundo_blanco.dibujar_casa(capa, X_CASA, ANCHO_CASA)
    pegar_con_contorno(lienzo, capa)
    CAPAS["casa"] = casa

    # LA NADA BLANCA ALREDEDOR (LA DERECHA SE QUEDA COMO ISLA HASTA DONDE ESTA CORALINE)
    mundo_blanco.blancura(lienzo, 420, False, 120)
    mundo_blanco.blancura(lienzo, 620, True, 40)

    personajes.dibujar_coraline_chica(lienzo, X_CORALINE, Y_PISO + 6, False)

    brillo(lienzo, (X_CASA + 40, 200), 140, (255, 255, 255), 50)
    orillas_oscuras(lienzo)

    return lienzo


def dibujar_vuelta(lienzo: pygame.Surface, tiempo: float) -> None:

    """UNA ELIPSE PUNTEADA ALREDEDOR DE LA CASA Y UN PUNTITO QUE LA RECORRE."""

    for i in range(28):
        angulo = i / 28 * math.pi * 2
        x = VUELTA.centerx + int(math.cos(angulo) * VUELTA.width / 2)
        y = VUELTA.centery + int(math.sin(angulo) * VUELTA.height / 2)
        if i % 2 == 0 and y < Y_PISO + 10:
            pygame.draw.rect(lienzo, (110, 100, 130), (x - 1, y - 1, 3, 3))

    angulo = tiempo * 1.5
    x = VUELTA.centerx + int(math.cos(angulo) * VUELTA.width / 2)
    y = VUELTA.centery + int(math.sin(angulo) * VUELTA.height / 2)
    pygame.draw.circle(lienzo, (40, 36, 50), (x, min(y, Y_PISO + 10)), 3)


def dibujar_gato(lienzo: pygame.Surface, tiempo: float) -> None:

    """EL GATO SE ASOMA POR LA ESQUINA DERECHA DE LA CASA (MEDIO CUERPO) Y SE VUELVE A ESCONDER."""

    casa = CAPAS["casa"]
    asomo = (math.sin(tiempo * 1.2) + 1) / 2
    sprite = personajes.sprite_gato(True)
    visible = int(sprite.get_width() * (0.3 + asomo * 0.7))

    x = casa.right - sprite.get_width() + visible
    lienzo.blit(sprite, (x, Y_PISO + 2 - sprite.get_height()), (sprite.get_width() - visible, 0, visible, sprite.get_height()))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    dibujar_vuelta(lienzo, tiempo)
    dibujar_gato(lienzo, tiempo)

    if tiempo % 2 < 1.4:
        detalles_ramas.marca_sorpresa(lienzo, X_CORALINE, Y_PISO + 6 - 92)

    mostrar(ventana, lienzo)
