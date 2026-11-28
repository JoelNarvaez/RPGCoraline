"""FONDO DIBUJADO CON CODIGO: "¿QUE NINAS?" Y LE SIRVE MAS JUGO.

La cocina del desayuno (cocina_ramas.py). Coraline pregunto por las otras
ninas. La otra madre se queda quieta un segundo de mas: todo se congela, el
vapor se detiene y los botones se quedan fijos en Coraline. Luego sonrie y le
sirve mas jugo de una jarra. Se usa en cap08_r06.

Lo que se mueve (ciclo de 7 s): primero el silencio (tinte frio, nada se
mueve, un "..." sobre ella); luego sale el globo "¿QUE NINAS?"; al final la
jarra se inclina y el jugo cae al vaso, que se llena.
"""

import pygame

from interfaz.fondos.pintura import capa_vacia, pegar_con_contorno, mostrar
from interfaz.fondos import sala_actrices
from interfaz.fondos import desayuno_otra_madre
from interfaz.fondos import detalles_ramas
from interfaz.fondos import partes_ramas
from interfaz.fondos import cocina_ramas

VASO = (cocina_ramas.X_MESA + 30, 228)          # esquina de arriba a la izquierda del vaso de jugo

CAPAS = {}


def dibujar_jarra(lienzo: pygame.Surface, inclinada: float) -> None:

    """LA JARRA DE JUGO SOBRE EL VASO; inclinada VA DE 0 (DERECHA) A 1 (SIRVIENDO)."""

    jarra = pygame.Surface((16, 20), pygame.SRCALPHA)
    pygame.draw.rect(jarra, (220, 236, 246), (2, 3, 11, 16), border_radius=2)
    pygame.draw.rect(jarra, (250, 170, 50), (3, 8, 9, 10))
    pygame.draw.arc(jarra, (220, 236, 246), (10, 6, 6, 9), -1.6, 1.6, 2)
    pygame.draw.polygon(jarra, (220, 236, 246), [(1, 3), (4, 0), (5, 3)])

    girada = pygame.transform.rotate(jarra, inclinada * 70)
    capa = capa_vacia()
    capa.blit(girada, (VASO[0] - 2 - girada.get_width() // 2, VASO[1] - 30))
    pegar_con_contorno(lienzo, capa)

    if inclinada > 0.9:
        pygame.draw.line(lienzo, (250, 180, 60), (VASO[0] + 2, VASO[1] - 14), (VASO[0] + 3, VASO[1] + 2), 2)


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = cocina_ramas.crear_base("normal")

    tiempo = pygame.time.get_ticks() / 1000
    fase = tiempo % 7

    lienzo = CAPAS["fijo"].copy()
    chocolate = desayuno_otra_madre.CHOCOLATE

    if fase < 2.5:
        # EL SEGUNDO DE MAS: TODO QUIETO (EL VAPOR Y LOS BOTONES SE CONGELAN) Y UN TINTE FRIO
        sala_actrices.dibujar_vapor(lienzo, chocolate[0], chocolate[1] - 10, 0)
        cocina_ramas.botones(lienzo, 0)
        detalles_ramas.oscurecer(lienzo, (40, 50, 90, 60))
        partes_ramas.globo_con_letras(lienzo, (cocina_ramas.CABEZA_CORALINE[0], 196), "...", cocina_ramas.CABEZA_CORALINE)
        mostrar(ventana, lienzo)
        return

    sala_actrices.dibujar_vapor(lienzo, chocolate[0], chocolate[1] - 10, tiempo)
    cocina_ramas.botones(lienzo, tiempo)

    if fase < 5:
        partes_ramas.globo_con_letras(lienzo, (540, 108), "¿QUÉ NIÑAS?", cocina_ramas.BOCA_MADRE, True, escala=2)
        dibujar_jarra(lienzo, 0)
    else:
        # LE SIRVE MAS JUGO: LA JARRA SE INCLINA Y EL VASO SE LLENA HASTA ARRIBA
        inclinada = min(1.0, (fase - 5) / 0.6)
        dibujar_jarra(lienzo, inclinada)
        if inclinada >= 1:
            lleno = min(3, int((fase - 5.6) * 4))
            pygame.draw.rect(lienzo, (250, 170, 50), (VASO[0], VASO[1] - lleno, 6, lleno + 1))

    mostrar(ventana, lienzo)
