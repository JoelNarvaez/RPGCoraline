"""FONDO DIBUJADO CON CODIGO: LA FUNCION QUE SE REPITE PARA SIEMPRE.

La funcion rara de teatro_funcion.py sigue en el escenario, pero ahora una
flecha enorme da vueltas alrededor del arco: el truco sale mal, todos
aplauden y vuelve a empezar. El perro de la fila de adelante lo explica con
un globo que dice PARA SIEMPRE. Coraline ya va subiendo por el pasillo hacia
el letrero verde de la salida. Se usa en cap04_r15.

Lo que se mueve: la flecha que gira, el truco fallido, los aplausos y la luz
de la salida.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, brillo, mostrar
from interfaz.fondos import teatro_vecinas
from interfaz.fondos import teatro_funcion
from interfaz.fondos import teatro_ramas
from interfaz.fondos import personajes
from interfaz.fondos import detalles_ramas

CENTRO_VUELTA = (430, 150)
RADIOS_VUELTA = (170, 110)
SALIDA = pygame.Rect(556, 246, 34, 14)
X_CORALINE = 598
X_PERRO = 555

CAPAS = {}


def crear_fijo() -> pygame.Surface:

    lienzo = teatro_vecinas.crear_fijo().copy()
    teatro_funcion.dibujar_ambiente_inquietante(lienzo)

    # LETRERO DE SALIDA
    pygame.draw.rect(lienzo, (20, 40, 30), SALIDA.inflate(4, 4))
    pygame.draw.rect(lienzo, (60, 200, 120), SALIDA)
    detalles_ramas.letras(lienzo, "SALIDA", SALIDA.x + 5, SALIDA.y + 5, (230, 255, 230))
    brillo(lienzo, SALIDA.center, 40, (90, 255, 150), 40)

    return lienzo


def dibujar_vuelta(lienzo: pygame.Surface, tiempo: float) -> None:

    """UNA FLECHA PUNTEADA QUE GIRA SIN PARAR ALREDEDOR DEL ESCENARIO."""

    capa = pygame.Surface((ANCHO, ALTO), pygame.SRCALPHA)
    giro = tiempo * 0.9

    for i in range(26):
        angulo = giro + i / 26 * math.pi * 1.7
        x = CENTRO_VUELTA[0] + int(math.cos(angulo) * RADIOS_VUELTA[0])
        y = CENTRO_VUELTA[1] + int(math.sin(angulo) * RADIOS_VUELTA[1])
        pygame.draw.circle(capa, (255, 226, 160, 90 + i * 6), (x, y), 3)

    # LA PUNTA DE LA FLECHA
    angulo = giro + math.pi * 1.7
    x = CENTRO_VUELTA[0] + math.cos(angulo) * RADIOS_VUELTA[0]
    y = CENTRO_VUELTA[1] + math.sin(angulo) * RADIOS_VUELTA[1]
    dx, dy = -math.sin(angulo) * RADIOS_VUELTA[0], math.cos(angulo) * RADIOS_VUELTA[1]
    largo = math.hypot(dx, dy)
    dx, dy = dx / largo, dy / largo

    punta = (x + dx * 14, y + dy * 14)
    izquierda = (x - dy * 9, y + dx * 9)
    derecha = (x + dy * 9, y - dx * 9)
    pygame.draw.polygon(capa, (255, 230, 160, 230), [punta, izquierda, derecha])

    lienzo.blit(capa, (0, 0))


def dibujar_explicacion(lienzo: pygame.Surface) -> None:

    """EL PERRO EXPLICA, CON VOZ DE PERRO EDUCADO: "PARA SIEMPRE"."""

    texto = "PARA SIEMPRE"
    ancho = detalles_ramas.ancho_letras(texto) + 12
    rect = pygame.Rect(X_PERRO - 40 - ancho // 2, teatro_ramas.Y_FILA_DELANTE - 70, ancho, 15)

    detalles_ramas.burbuja(lienzo, rect, (X_PERRO - 34, teatro_ramas.Y_FILA_DELANTE - 28))
    detalles_ramas.letras(lienzo, texto, rect.x + 6, rect.y + 5, detalles_ramas.COLOR_TINTA)


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    teatro_vecinas.dibujar_focos(lienzo, tiempo)
    teatro_funcion.dibujar_aura_magica(lienzo, tiempo)
    teatro_vecinas.dibujar_actrices(lienzo, tiempo)
    teatro_funcion.dibujar_truco_fallido(lienzo, tiempo)
    dibujar_vuelta(lienzo, tiempo)

    teatro_ramas.dibujar_perros(lienzo, tiempo, False)
    teatro_funcion.dibujar_aplausos(lienzo, tiempo)

    # CORALINE SUBE POR EL PASILLO HACIA LA SALIDA (DE ESPALDAS AL ESCENARIO)
    rebote = int(abs(math.sin(tiempo * 5)) * 2)
    personajes.dibujar_coraline_chica(lienzo, X_CORALINE, ALTO - 4 - rebote, True)

    dibujar_explicacion(lienzo)

    mostrar(ventana, lienzo)
