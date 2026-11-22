"""FONDO DIBUJADO CON CODIGO: LA MANO SALTA AL MANTEL Y CAE AL POZO.

El mismo claro de te_pozo.py, pero mas de cerca: el pozo se ve grande, con el
mantel de cuadros encima y las tacitas en las orillas. Coraline esta parada a
un lado y estira el brazo: del cordel le cuelga la llave negra, justo encima
del mantel, como carnada. La mano de la otra madre sale del pasto, salta
hacia la llave... y el mantel cede: la mano se hunde en la boca del pozo con
todo y tacitas. Se usa en cap13_n03 y en su rama cap13_r03.

Lo que se mueve (ciclo de 7 segundos): el pasto que se agita, el salto de la
mano en arco, el mantel que se hunde, las tacitas que caen, las rayitas de
caida y la llave que se mece.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO
from interfaz.fondos.pintura import COLOR_CONTORNO
from interfaz.fondos.pintura import mezclar, orillas_oscuras, mostrar
from interfaz.fondos import personajes
from interfaz.fondos import jardin_pozo

Y_PISO = 312
POZO = (548, 300)
ANCHO_POZO = 140
BOCA = pygame.Rect(POZO[0] - ANCHO_POZO // 2 + 5, POZO[1] - ANCHO_POZO // 6 + 3, ANCHO_POZO - 10, ANCHO_POZO // 3 - 6)
X_CORALINE = 440
MANO_CORALINE = (X_CORALINE + 30, Y_PISO - 56)
LLAVE = (528, Y_PISO - 30)
SALIDA = (400, Y_PISO + 24)              # de donde salta la mano (el pasto alto)
CICLO = 7.0

TACITAS = [(-52, 0, (120, 160, 220)), (52, 0, (230, 150, 170)), (-30, 10, (240, 210, 110)), (30, 10, (150, 200, 150))]

CAPAS = {}


def crear_fijo() -> pygame.Surface:

    lienzo = pygame.Surface((ANCHO, ALTO))
    jardin_pozo.dibujar_cielo(lienzo, "tarde")
    jardin_pozo.dibujar_prado(lienzo, "tarde")

    # MAS CERCA: EL PISO SUBE Y EL PASTO SE VE MAS GRANDE
    pygame.draw.rect(lienzo, (106, 146, 70), (0, 268, ANCHO, ALTO - 268))
    for k in range(60):
        x = (k * 47) % ANCHO
        y = 272 + (k * 31) % 80
        pygame.draw.line(lienzo, (84, 120, 58), (x, y), (x + 1, y - 6))

    jardin_pozo.dibujar_pozo(lienzo, POZO, ANCHO_POZO, "abierto")

    # CORALINE CON EL BRAZO ESTIRADO SOSTENIENDO EL CORDEL
    personajes.dibujar_coraline_chica(lienzo, X_CORALINE, Y_PISO, True)
    pygame.draw.line(lienzo, COLOR_CONTORNO, (X_CORALINE + 8, Y_PISO - 52), MANO_CORALINE, 5)
    pygame.draw.line(lienzo, personajes.CORALINE_COLORES["B"], (X_CORALINE + 8, Y_PISO - 52), MANO_CORALINE, 3)
    pygame.draw.circle(lienzo, personajes.CORALINE_COLORES["F"], MANO_CORALINE, 2)

    orillas_oscuras(lienzo)

    return lienzo


def fase_del_ciclo(tiempo: float) -> float:

    return tiempo % CICLO


def dibujar_mantel_y_tacitas(lienzo: pygame.Surface, tiempo: float) -> None:

    """EL MANTEL ENTERO, O HUNDIENDOSE DESPUES DE QUE LA MANO CAE ENCIMA; LAS TACITAS SE VAN CON EL."""

    fase = fase_del_ciclo(tiempo)

    if fase < 3.0:
        hundido = 0
    elif fase < 4.2:
        hundido = int((fase - 3.0) / 1.2 * 12)
    else:
        hundido = -1                                          # ya se fue al fondo: solo queda la boca negra

    if hundido >= 0:
        jardin_pozo.dibujar_mantel(lienzo, BOCA, hundido)

    for dx, dy, color in TACITAS:
        x = POZO[0] + dx
        y = BOCA.centery + dy
        if hundido > 0:
            # SE RESBALAN HACIA EL CENTRO Y SE HUNDEN
            x = x - int(dx * hundido / 14)
            y = y + hundido
        if hundido < 0:
            continue
        jardin_pozo.dibujar_tacita(lienzo, x, y, color)

    if 3.0 <= fase < 4.6:
        # RAYITAS DE CAIDA QUE SUBEN DE LA BOCA
        for k in range(5):
            x = BOCA.x + 14 + k * (BOCA.width - 28) // 4
            largo = 4 + int((fase - 3.0) * 8)
            pygame.draw.line(lienzo, (240, 240, 230), (x, BOCA.y - 4), (x, BOCA.y - 4 - largo))


def dibujar_mano(lienzo: pygame.Surface, tiempo: float) -> None:

    """LA MANO: SE ESCONDE EN EL PASTO, SALTA EN ARCO HACIA LA LLAVE Y CAE AL MANTEL."""

    fase = fase_del_ciclo(tiempo)

    if fase < 1.8:
        # ESCONDIDA: SOLO SE AGITA EL PASTO Y SE VEN LAS UNAS
        sacude = int(math.sin(tiempo * 30) * 2) if fase > 0.8 else 0
        x, y = SALIDA
        for k in range(6):
            pygame.draw.line(lienzo, (90, 140, 60), (x - 8 + k * 3, y + 6), (x - 8 + k * 3 + sacude, y - 10))
        if fase > 0.8:
            lienzo.set_at((x + 1, y - 3), personajes.MANO_UNAS)
            lienzo.set_at((x + 4, y - 2), personajes.MANO_UNAS)
        return

    if fase < 3.0:
        # EL SALTO: UN ARCO DESDE EL PASTO HASTA EL CENTRO DEL MANTEL, PASANDO POR LA LLAVE
        t = (fase - 1.8) / 1.2
        destino = (BOCA.centerx, BOCA.centery + 2)
        x = int(SALIDA[0] + (destino[0] - SALIDA[0]) * t)
        y = int(SALIDA[1] + (destino[1] - SALIDA[1]) * t - math.sin(t * math.pi) * 70)
        personajes.dibujar_mano_otra_madre(lienzo, x, y, True, tiempo, 2)
        return

    if fase < 4.2:
        # SE HUNDE CON EL MANTEL
        hundido = int((fase - 3.0) / 1.2 * 18)
        recorte = lienzo.subsurface(pygame.Rect(0, 0, ANCHO, BOCA.centery + 6))
        personajes.dibujar_mano_otra_madre(recorte, BOCA.centerx, BOCA.centery + 2 + hundido, True, tiempo * 3, 2)


def dibujar_llave(lienzo: pygame.Surface, tiempo: float) -> None:

    """LA LLAVE NEGRA QUE CUELGA DEL CORDEL, MECIENDOSE SOBRE EL MANTEL."""

    mece = int(math.sin(tiempo * 2.2) * 4)
    llave = (LLAVE[0] + mece, LLAVE[1])
    pygame.draw.line(lienzo, (236, 230, 214), MANO_CORALINE, (llave[0], llave[1] - 6))
    pygame.draw.circle(lienzo, COLOR_CONTORNO, (llave[0], llave[1] - 4), 3, 1)
    pygame.draw.line(lienzo, COLOR_CONTORNO, (llave[0], llave[1] - 2), (llave[0], llave[1] + 8), 2)
    pygame.draw.line(lienzo, COLOR_CONTORNO, (llave[0], llave[1] + 6), (llave[0] + 3, llave[1] + 6), 2)
    pygame.draw.line(lienzo, COLOR_CONTORNO, (llave[0], llave[1] + 3), (llave[0] + 2, llave[1] + 3), 1)
    if (tiempo % 2) < 0.2:
        lienzo.set_at((llave[0] - 2, llave[1]), (255, 255, 240))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    jardin_pozo.dibujar_pasto_alto(lienzo, tiempo, 370, 430, Y_PISO + 30, (80, 126, 56))
    dibujar_mantel_y_tacitas(lienzo, tiempo)
    dibujar_llave(lienzo, tiempo)
    dibujar_mano(lienzo, tiempo)
    jardin_pozo.dibujar_pasto_alto(lienzo, tiempo, 600, ANCHO, Y_PISO + 40, (80, 126, 56))

    mostrar(ventana, lienzo)
