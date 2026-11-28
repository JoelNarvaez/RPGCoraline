"""FONDO DIBUJADO CON CODIGO: CORALINE DIBUJA LA CASA DESDE EL JARDIN.

Muy de cerca, sobre el escritorio del cuarto de la mama (mama_papeles.py):
una hoja blanca y la mano de Coraline con un lapiz. El dibujo se va haciendo
solo, trazo por trazo: el techo, las chimeneas, las ventanas, el pozo... y
al final, junto a la casa, un signo de pregunta: no tiene idea de cuantas
puertas hay por dentro. La lluvia corre por la ventana del fondo. Se usa en
cap01_r18.

La escena se dibuja a la mitad (320 x 180) y se agranda al doble.

Lo que se mueve (ciclo de 10 s): los trazos que aparecen uno por uno, el lapiz
que los sigue, el signo de pregunta al final y la lluvia.
"""

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, degradado, pegar_con_contorno, mostrar
from interfaz.fondos import personajes
from interfaz.fondos import partes_ramas

MITAD = (ANCHO // 2, ALTO // 2)
HOJA = pygame.Rect(190, 60, 120, 90)
LAPIZ_GRIS = (70, 70, 80)

# LOS TRAZOS DEL DIBUJO, EN ORDEN (CADA UNO ES UNA LINEA DENTRO DE LA HOJA)
TRAZOS = [
    ((20, 70), (100, 70)),                                    # el piso
    ((30, 70), (30, 40)), ((90, 70), (90, 40)),               # paredes
    ((24, 40), (60, 18)), ((60, 18), (96, 40)), ((24, 40), (96, 40)),   # techo
    ((40, 28), (40, 16)), ((46, 24), (46, 16)), ((40, 16), (46, 16)),   # chimenea
    ((72, 26), (72, 14)), ((78, 30), (78, 14)), ((72, 14), (78, 14)),   # otra chimenea
    ((38, 48), (48, 48)), ((48, 48), (48, 56)), ((38, 56), (48, 56)), ((38, 48), (38, 56)),   # ventana
    ((72, 48), (82, 48)), ((82, 48), (82, 56)), ((72, 56), (82, 56)), ((72, 48), (72, 56)),   # ventana
    ((56, 70), (56, 56)), ((56, 56), (64, 56)), ((64, 56), (64, 70)),   # puerta de entrada
    ((104, 74), (116, 74)), ((104, 74), (104, 70)), ((116, 74), (116, 70)), ((104, 70), (116, 70)),   # el pozo
]

CAPAS = {}


def crear_fondo() -> pygame.Surface:

    """LA MADERA DEL ESCRITORIO, UN PEDAZO DE VENTANA CON LLUVIA ARRIBA Y LA HOJA EN BLANCO."""

    fondo = pygame.Surface(MITAD)
    degradado(fondo, pygame.Rect(0, 0, MITAD[0], MITAD[1]), (120, 84, 60), (90, 60, 44), 6)
    for y in range(4, MITAD[1], 12):
        pygame.draw.line(fondo, (104, 72, 52), (0, y), (MITAD[0], y + 3))

    pygame.draw.rect(fondo, (160, 170, 190), (230, 0, 90, 34))
    pygame.draw.rect(fondo, (90, 70, 60), (230, 0, 90, 34), 3)

    capa = pygame.Surface(MITAD, pygame.SRCALPHA)
    pygame.draw.rect(capa, (248, 246, 240), HOJA)
    pygame.draw.rect(capa, (230, 226, 216), (HOJA.x + 4, HOJA.bottom, HOJA.width - 4, 3))
    con_orilla = pygame.Surface(MITAD, pygame.SRCALPHA)
    pegar_con_contorno(con_orilla, capa)
    fondo.blit(con_orilla, (0, 0))

    return fondo


def punta_actual(tiempo: float) -> tuple:

    """CUANTOS TRAZOS YA ESTAN Y DONDE VA LA PUNTA DEL LAPIZ (EN 7 s SE DIBUJA TODO)."""

    fase = min(1.0, (tiempo % 10) / 7)
    avance = fase * len(TRAZOS)
    hechos = int(avance)

    if hechos >= len(TRAZOS):
        a, b = TRAZOS[-1]
        return hechos, (HOJA.x + b[0], HOJA.y + b[1])

    a, b = TRAZOS[hechos]
    k = avance - hechos
    punta = (HOJA.x + a[0] + (b[0] - a[0]) * k, HOJA.y + a[1] + (b[1] - a[1]) * k)

    return hechos, (int(punta[0]), int(punta[1]))


def dibujar_lapiz(mitad: pygame.Surface, punta: tuple) -> None:

    """LA MANO CON GUANTE Y EL LAPIZ AMARILLO, CON LA PUNTA DONDE SE ESTA DIBUJANDO."""

    capa = pygame.Surface(MITAD, pygame.SRCALPHA)
    x, y = punta
    pygame.draw.line(capa, (240, 200, 70), (x, y), (x + 18, y + 22), 3)
    pygame.draw.line(capa, (230, 180, 140), (x, y), (x + 3, y + 4), 2)
    pygame.draw.ellipse(capa, personajes.AZUL_OSCURO, (x + 12, y + 16, 16, 14))
    pygame.draw.polygon(capa, personajes.AMARILLO, [(x + 20, y + 28), (x + 30, y + 22), (x + 60, MITAD[1] + 4), (x + 40, MITAD[1] + 4)])
    con_orilla = pygame.Surface(MITAD, pygame.SRCALPHA)
    pegar_con_contorno(con_orilla, capa)
    mitad.blit(con_orilla, (0, 0))


def dibujar_lluvia(mitad: pygame.Surface, tiempo: float) -> None:

    for i in range(10):
        x = 234 + (i * 9) % 84
        y = int((tiempo * 40 + i * 7) % 30) + 2
        pygame.draw.line(mitad, (200, 210, 230), (x, y), (x - 1, y + 3))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fondo" not in CAPAS:
        CAPAS["fondo"] = crear_fondo()

    tiempo = pygame.time.get_ticks() / 1000

    mitad = CAPAS["fondo"].copy()
    dibujar_lluvia(mitad, tiempo)

    hechos, punta = punta_actual(tiempo)
    for a, b in TRAZOS[:hechos]:
        pygame.draw.line(mitad, LAPIZ_GRIS, (HOJA.x + a[0], HOJA.y + a[1]), (HOJA.x + b[0], HOJA.y + b[1]))
    if hechos < len(TRAZOS):
        a = TRAZOS[hechos][0]
        pygame.draw.line(mitad, LAPIZ_GRIS, (HOJA.x + a[0], HOJA.y + a[1]), punta)

    if tiempo % 10 > 7.3:
        partes_ramas.letras_al_reves(mitad, "?", HOJA.x + 6, HOJA.y + 8, (200, 60, 80), 3, False)

    dibujar_lapiz(mitad, punta)

    lienzo = pygame.transform.scale(mitad, (ANCHO, ALTO))
    partes_ramas.orillas(lienzo)

    mostrar(ventana, lienzo)
