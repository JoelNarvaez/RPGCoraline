"""FONDO DIBUJADO CON CODIGO: LA OTRA MADRE SE RIE DEL BERRINCHE.

La entrada de la otra casa (la de bienvenida_otra_madre.py), con la puerta
al pasillo frio todavia abierta. La otra madre se tapa la boca y se rie
bajito ("je je"), como de un berrinche de niña chiquita. En una nube cuenta
su mentira: los papas de verdad se van con sus maletas, de espaldas. Coraline
aprieta los puños, enojada. El gato sigue en su rincon. Se usa en cap05_r05.

Lo que se mueve: la risa (letras que suben), la venita de enojo de Coraline,
los botones de la otra madre y el gato que parpadea.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, capa_vacia, pegar_con_contorno, brillo, orillas_oscuras, mostrar
from interfaz.fondos import despedida_otros
from interfaz.fondos import bienvenida_otra_madre
from interfaz.fondos import personajes
from interfaz.fondos import detalles_ramas

Y_PISO = bienvenida_otra_madre.Y_PISO
X_GATO = bienvenida_otra_madre.X_GATO
X_CORALINE = 480
X_MADRE = 572
NUBE = pygame.Rect(452, 44, 104, 64)

CAPAS = {}


def dibujar_papas_yendose(lienzo: pygame.Surface) -> None:

    """DENTRO DE LA NUBE: DOS FIGURITAS DE ESPALDAS CON MALETAS, CAMINANDO HACIA LA ORILLA."""

    for i, (pelo, ropa) in enumerate([((70, 48, 36), (46, 66, 58)), ((120, 70, 50), (150, 60, 70))]):
        x = NUBE.x + 64 + i * 18
        y = NUBE.y + 22
        pygame.draw.circle(lienzo, pelo, (x, y), 5)
        pygame.draw.rect(lienzo, ropa, (x - 5, y + 5, 10, 14))
        pygame.draw.line(lienzo, (60, 50, 60), (x - 3, y + 19), (x - 3, y + 26), 2)
        pygame.draw.line(lienzo, (60, 50, 60), (x + 3, y + 19), (x + 3, y + 26), 2)
        pygame.draw.rect(lienzo, (150, 100, 60), (x + 6, y + 14, 8, 7))

    # FLECHITA: SE VAN
    pygame.draw.line(lienzo, (120, 110, 130), (NUBE.x + 30, NUBE.y + 40), (NUBE.x + 52, NUBE.y + 40), 2)
    pygame.draw.polygon(lienzo, (120, 110, 130), [(NUBE.x + 52, NUBE.y + 36), (NUBE.x + 58, NUBE.y + 40), (NUBE.x + 52, NUBE.y + 44)])


def crear_fijo() -> pygame.Surface:

    lienzo = pygame.Surface((ANCHO, ALTO))

    despedida_otros.dibujar_entrada(lienzo)
    bienvenida_otra_madre.dibujar_pasillo_oscuro(lienzo)

    capa = capa_vacia()
    personajes.dibujar_otra_madre(capa, X_MADRE, "normal")
    pegar_con_contorno(lienzo, capa)

    personajes.dibujar_coraline_chica(lienzo, X_CORALINE, Y_PISO, True)

    detalles_ramas.nube(lienzo, NUBE, (X_MADRE - 10, 112))
    dibujar_papas_yendose(lienzo)

    brillo(lienzo, (X_MADRE, 190), 110, (255, 200, 150), 36)
    orillas_oscuras(lienzo)

    return lienzo


def dibujar_risa(lienzo: pygame.Surface, tiempo: float) -> None:

    """LA MANO PALIDA TAPANDO LA BOCA Y LOS "JE" QUE SUBEN Y SE BORRAN."""

    ojos = personajes.ojos_otra_madre(X_MADRE)
    boca = ((ojos[0][0] + ojos[1][0]) // 2, ojos[0][1] + 12)

    # EL BRAZO SUBE DESDE LA CINTURA Y LA MANO (CON SUS DEDOS LARGOS) TAPA LA BOCA
    pygame.draw.line(lienzo, detalles_ramas.COLOR_CONTORNO, (X_MADRE + 9, 196), (boca[0] + 6, boca[1] + 4), 5)
    pygame.draw.line(lienzo, (70, 40, 44), (X_MADRE + 9, 196), (boca[0] + 6, boca[1] + 4), 3)
    pygame.draw.ellipse(lienzo, detalles_ramas.COLOR_CONTORNO, (boca[0] - 6, boca[1] - 3, 14, 9))
    pygame.draw.ellipse(lienzo, (236, 226, 220), (boca[0] - 5, boca[1] - 2, 12, 7))
    for i in range(3):
        pygame.draw.line(lienzo, (200, 190, 190), (boca[0] - 4, boca[1] + i * 2), (boca[0] + 5, boca[1] + i * 2))

    for i in range(2):
        fase = (tiempo * 0.7 + i / 2) % 1
        capa = pygame.Surface((20, 10), pygame.SRCALPHA)
        detalles_ramas.letras(capa, "JE", 1, 1, (250, 220, 230, 255), 2)
        capa.set_alpha(int(255 * (1 - fase)))
        lienzo.blit(capa, (boca[0] + 14 + i * 6, boca[1] - 8 - int(fase * 24)))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    bienvenida_otra_madre.dibujar_aire_frio(lienzo, tiempo)
    personajes.dibujar_botones(lienzo, personajes.ojos_otra_madre(X_MADRE), tiempo, False, True)
    dibujar_risa(lienzo, tiempo)
    personajes.dibujar_gato(lienzo, X_GATO, Y_PISO + 2, True, tiempo)

    if math.sin(tiempo * 5) > -0.3:
        detalles_ramas.marca_enojo(lienzo, X_CORALINE + 14, Y_PISO - 94)

    mostrar(ventana, lienzo)
