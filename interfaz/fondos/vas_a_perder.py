"""FONDO DIBUJADO CON CODIGO: "VEMOS QUE TU GATO NO ESTA. VEMOS QUE VAS A PERDER".

El atico con el hombre de ratas (ratas_partes.py), entero. Le dice a
Coraline lo que ven, y en su globo pasan tres dibujos, uno por frase: la
silueta punteada del gato (no esta), Coraline chiquita sola, y un reloj de
arena vacio (vas a perder). Coraline traga saliva. Se usa en cap10_r10.

Lo que se mueve (ciclo de 7.5 s): los tres dibujos del globo, el hombre de
ratas que se remueve al hablar, los ojos rojos y la neblina.
"""

import pygame

from interfaz.fondos.pintura import capa_vacia, pegar_con_contorno, mostrar
from interfaz.fondos import personajes
from interfaz.fondos import atico_otro
from interfaz.fondos import atico_voz
from interfaz.fondos import detalles_ramas
from interfaz.fondos import cocina_ramas
from interfaz.fondos import ratas_partes

Y_PISO = ratas_partes.Y_PISO
X_CORALINE = 380
GLOBO = (476, 90)

CAPAS = {}


def dibujar_sin_gato(lienzo: pygame.Surface, x: int, y: int) -> None:

    if "silueta" not in CAPAS:
        gato = personajes.sprite_gato(True)
        CAPAS["silueta"] = detalles_ramas.silueta_punteada(pygame.transform.scale(gato, (gato.get_width() // 2, gato.get_height() // 2)), (60, 60, 70))

    silueta = CAPAS["silueta"]
    lienzo.blit(silueta, (x - silueta.get_width() // 2, y - silueta.get_height() // 2))


def dibujar_sola(lienzo: pygame.Surface, x: int, y: int) -> None:

    sprite = personajes.sprite_coraline_chica(True)
    chica = pygame.transform.scale(sprite, (sprite.get_width() // 4, sprite.get_height() // 4))
    lienzo.blit(chica, (x - chica.get_width() // 2, y - chica.get_height() // 2))


def dibujar_reloj_vacio(lienzo: pygame.Surface, x: int, y: int) -> None:

    capa = capa_vacia()
    pygame.draw.rect(capa, (120, 84, 60), (x - 6, y - 10, 12, 2))
    pygame.draw.rect(capa, (120, 84, 60), (x - 6, y + 8, 12, 2))
    pygame.draw.polygon(capa, (190, 200, 220), [(x - 4, y - 8), (x + 4, y - 8), (x, y)])
    pygame.draw.polygon(capa, (190, 200, 220), [(x, y), (x + 4, y + 8), (x - 4, y + 8)])
    pygame.draw.polygon(capa, (220, 190, 120), [(x, y + 4), (x + 4, y + 8), (x - 4, y + 8)])
    pegar_con_contorno(lienzo, capa)


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = ratas_partes.crear_base(X_CORALINE)

    tiempo = pygame.time.get_ticks() / 1000
    fase = tiempo % 7.5

    lienzo = CAPAS["fijo"].copy()

    atico_otro.dibujar_ojos_rojos(lienzo, tiempo, atico_voz.OJOS)
    ratas_partes.hombre_entero(lienzo, tiempo)

    if fase < 2.5:
        cocina_ramas.globo_dibujo(lienzo, GLOBO, 22, 22, dibujar_sin_gato, ratas_partes.CARA_HOMBRE)
    elif fase < 5:
        cocina_ramas.globo_dibujo(lienzo, GLOBO, 22, 22, dibujar_sola, ratas_partes.CARA_HOMBRE)
    else:
        cocina_ramas.globo_dibujo(lienzo, GLOBO, 22, 22, dibujar_reloj_vacio, ratas_partes.CARA_HOMBRE)
        detalles_ramas.gotita(lienzo, X_CORALINE - 10, Y_PISO - 88)

    atico_otro.dibujar_neblina(lienzo, tiempo)

    mostrar(ventana, lienzo)
