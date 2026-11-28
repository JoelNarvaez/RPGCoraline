"""FONDO DIBUJADO CON CODIGO: "A VECES SI, A VECES NO". NUNCA LA PIERDAS.

La sala de las actrices (sala_ramas.py), con la comoda de piedra_spink.py.
La senorita Spink se encoge de hombros (rayitas a los lados): en su nube, la
piedra con agujero brilla frente a una sombra de ojos rojos... que a veces
se va y a veces no. Luego baja la voz y le pide que nunca la pierda (un globo
chiquito, como susurro). Se usa en cap02_r23.

Lo que se mueve (ciclo de 6 s): la sombra que retrocede o se queda, la luz de
la piedra, el globo del susurro y los ojos de Spink.
"""

import math

import pygame

from interfaz.fondos.pintura import capa_vacia, pegar_con_contorno, mostrar
from interfaz.fondos import personajes
from interfaz.fondos import piedra_spink
from interfaz.fondos import detalles_ramas
from interfaz.fondos import partes_ramas
from interfaz.fondos import sala_ramas
from interfaz.fondos import piedra

X_SPINK = piedra_spink.X_SPINK
NUBE = pygame.Rect(472, 82, 84, 52)

CAPAS = {}


def crear_fijo() -> pygame.Surface:

    lienzo = sala_ramas.crear_sala("normal", "normal", False, False, x_spink=X_SPINK, x_forcible=0)
    capa = capa_vacia()
    piedra_spink.dibujar_comoda(capa)
    pegar_con_contorno(lienzo, capa)

    return lienzo


def dibujar_nube(lienzo: pygame.Surface, tiempo: float) -> None:

    detalles_ramas.nube(lienzo, NUBE, (X_SPINK - 4, 170))

    x, y = NUBE.centerx, NUBE.centery
    fase = tiempo % 6
    se_va = int(tiempo / 6) % 2 == 0

    # LA SOMBRA: AVANZA HACIA LA PIEDRA Y, SI ESTA VEZ "SIRVE", RETROCEDE
    if fase < 3 or not se_va:
        avance = min(1.0, fase / 2)
    else:
        avance = max(0.0, 1 - (fase - 3) / 1.5)
    sx = x + 26 - int(avance * 12)
    pygame.draw.ellipse(lienzo, (40, 30, 50), (sx - 8, y - 12, 16, 24))
    pygame.draw.rect(lienzo, (230, 50, 50), (sx - 4, y - 6, 2, 2))
    pygame.draw.rect(lienzo, (230, 50, 50), (sx + 2, y - 6, 2, 2))

    piedra.dibujar_piedra(lienzo, x - 14, y, 2, 4, 0)
    late = (math.sin(tiempo * 4) + 1) / 2
    detalles_ramas.luz(lienzo, (x - 14, y), 14, (200, 255, 220), int(20 + late * 40))

    simbolo = "?" if not se_va and fase > 3 else ""
    if simbolo:
        detalles_ramas.letras(lienzo, simbolo, x - 2, NUBE.y + 6, (90, 70, 110), 2)


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    personajes.dibujar_ojos_spink(lienzo, X_SPINK, tiempo, False)

    # SE ENCOGE DE HOMBROS: RAYITAS QUE SUBEN A LOS LADOS
    if math.sin(tiempo * 3) > 0.3:
        for lado in (-1, 1):
            pygame.draw.line(lienzo, (240, 230, 220), (X_SPINK + lado * 26, 200), (X_SPINK + lado * 30, 194))

    dibujar_nube(lienzo, tiempo)

    if tiempo % 6 > 4:
        partes_ramas.globo_con_letras(lienzo, (X_SPINK + 6, 150), "NUNCA LA PIERDAS", sala_ramas.boca_spink(X_SPINK),
                                      False, (230, 220, 240), (90, 60, 110))

    mostrar(ventana, lienzo)
