"""FONDO DIBUJADO CON CODIGO: EL ESPEJO TAPADO CON UNA SABANA.

El pasillo del espejo (espejo_pasillo.py). Coraline cubrio el espejo con una
sabana blanca que cuelga hasta el piso. Detras se oye un golpecito en el
vidrio, muy suave, y luego otro ("toc"), y la tela se mueve un poquito. El
gato ni se inmuta: sigue sentado frente al espejo, esperando. Se usa en
cap05_r15.

sabana_jalon.py (cap05_r24) usa dibujar_sabana() con la sabana cayendose.

Lo que se mueve: los "toc" (cada 2 segundos, uno y luego otro) con una onda
en la tela, y el gato que parpadea.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, COLOR_CONTORNO, orillas_oscuras, mostrar
from interfaz.fondos import espejo_pasillo
from interfaz.fondos import sala_actrices
from interfaz.fondos import personajes
from interfaz.fondos import detalles_ramas

Y_PISO = espejo_pasillo.Y_PISO
ESPEJO = espejo_pasillo.ESPEJO
X_CORALINE = 452
X_GATO = 540

TELA = (214, 212, 206)
TELA_SOMBRA = (170, 168, 166)

CAPAS = {}


def dibujar_sabana(lienzo: pygame.Surface, caida: float, onda: float) -> None:

    """LA SABANA SOBRE EL ESPEJO. caida 0 = LO TAPA TODO; 1 = YA RESBALO HASTA ABAJO A LA IZQUIERDA.
    onda MUEVE LOS PLIEGUES (UN TOQUIDO DESDE ADENTRO)."""

    arriba_izq = (ESPEJO.x - 6 - int(caida * 24), ESPEJO.y + 10 + int(caida * 150))
    arriba_der = (ESPEJO.right + 6 - int(caida * 14), ESPEJO.y + 10 + int(caida * 96))
    abajo_der = (ESPEJO.right + 10 - int(caida * 6), Y_PISO + 2)
    abajo_izq = (ESPEJO.x - 12 - int(caida * 30), Y_PISO + 2)

    forma = [arriba_izq, arriba_der, abajo_der, abajo_izq]
    capa = pygame.Surface((ANCHO, ALTO), pygame.SRCALPHA)
    pygame.draw.polygon(capa, TELA, forma)

    # ARRIBA LA TELA SE AMOLDA AL ARCO DEL MARCO (O SE ARRUGA SI YA VA CAYENDO)
    ancho = arriba_der[0] - arriba_izq[0]
    alto_arco = int(36 * (1 - caida)) + 8
    pygame.draw.ellipse(capa, TELA, (arriba_izq[0], min(arriba_izq[1], arriba_der[1]) - alto_arco // 2,
                                     ancho, alto_arco + abs(arriba_izq[1] - arriba_der[1])))

    # SOMBRA DEL LADO DERECHO
    pygame.draw.polygon(capa, TELA_SOMBRA, [(arriba_der[0] - 14, arriba_der[1] + 4), arriba_der, abajo_der,
                                           (abajo_der[0] - 18, abajo_der[1])])

    silueta = pygame.mask.from_surface(capa, 127).to_surface(setcolor=COLOR_CONTORNO, unsetcolor=(0, 0, 0, 0))
    for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
        lienzo.blit(silueta, (dx, dy))
    lienzo.blit(capa, (0, 0))

    # PLIEGUES QUE CAEN HACIA EL PISO
    for i in range(5):
        k = (i + 1) / 6
        x_arriba = int(arriba_izq[0] + (arriba_der[0] - arriba_izq[0]) * k)
        y_arriba = int(arriba_izq[1] + (arriba_der[1] - arriba_izq[1]) * k) + 6
        x_abajo = int(abajo_izq[0] + (abajo_der[0] - abajo_izq[0]) * k) + int(math.sin(onda + i) * 3)
        pygame.draw.line(lienzo, TELA_SOMBRA, (x_arriba, y_arriba), (x_abajo, Y_PISO), 2)

    # LA ORILLA DE ABAJO, ONDULADA, ARRASTRANDO EN EL PISO
    puntos = [(abajo_izq[0] + k * (abajo_der[0] - abajo_izq[0]) // 10, Y_PISO + (k % 2) * 3) for k in range(11)]
    pygame.draw.lines(lienzo, TELA_SOMBRA, False, puntos, 2)


def crear_fijo() -> pygame.Surface:

    lienzo = pygame.Surface((ANCHO, ALTO))

    espejo_pasillo.dibujar_pasillo(lienzo)
    espejo_pasillo.dibujar_marco(lienzo)

    sala_actrices.dibujar_coraline(lienzo, X_CORALINE, True)
    orillas_oscuras(lienzo)

    return lienzo


def dibujar_toc(lienzo: pygame.Surface, tiempo: float) -> None:

    """DOS "TOC" SEGUIDOS CADA 4 SEGUNDOS, CON UNA ONDITA EN LA TELA."""

    fase = tiempo % 4

    for inicio, x, y in [(0.0, ESPEJO.centerx - 10, ESPEJO.y + 70), (0.9, ESPEJO.centerx + 8, ESPEJO.y + 96)]:
        if inicio <= fase < inicio + 0.7:
            capa = pygame.Surface((30, 12), pygame.SRCALPHA)
            detalles_ramas.letras(capa, "TOC", 1, 1, (70, 60, 80, 255), 2)
            capa.set_alpha(int(255 * (1 - (fase - inicio) / 0.7)))
            lienzo.blit(capa, (x - 12, y - int((fase - inicio) * 10)))
            pygame.draw.circle(lienzo, TELA_SOMBRA, (x, y + 16), 6 + int((fase - inicio) * 10), 1)


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    fuerza = 1.0 if tiempo % 4 < 1.6 else 0.0
    dibujar_sabana(lienzo, 0, tiempo * 6 * fuerza)
    dibujar_toc(lienzo, tiempo)
    personajes.dibujar_gato(lienzo, X_GATO, Y_PISO + 4, True, tiempo)

    mostrar(ventana, lienzo)
