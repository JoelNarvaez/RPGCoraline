"""FONDO DIBUJADO CON CODIGO: EL GATO ESQUIVA A CORALINE Y SE SUBE A LO ALTO DEL MURO.

Coraline quiso atrapar al gato. El gato se subio al pilar mas alto del muro
de piedra (el de exterior_gato) y desde ahi la mira con desprecio: "Que
modales". Coraline se queda abajo con la boca abierta, porque aqui el gato
habla. Se usa en cap04_r08.

Lo que se mueve: el globo del gato aparece y desaparece, la cola del gato se
mueve molesta y a Coraline le salen rayitas de sorpresa.
"""

import math

import pygame

from interfaz.fondos.pintura import capa_vacia, pegar_con_contorno, brillo, mostrar
from interfaz.fondos import exterior_gato
from interfaz.fondos import gato_dialogo
from interfaz.fondos import personajes
from interfaz.fondos import detalles_ramas

Y_PISO = 300
X_CORALINE = 506
PILAR = pygame.Rect(578, 196, 52, 82)          # el pilar alto, encima del muro
X_GATO = PILAR.centerx

CAPAS = {}


def dibujar_pilar(capa: pygame.Surface) -> None:

    """UN PILAR DE PIEDRA CON SU REMATE, CON LOS MISMOS COLORES DEL MURO."""

    pygame.draw.rect(capa, (55, 47, 59), PILAR)

    for fila in range(4):
        y = PILAR.y + 6 + fila * 19
        x = PILAR.x + (4 if fila % 2 else -8)
        for columna in range(3):
            pygame.draw.rect(capa, (77, 65, 76), (x + columna * 22, y, 19, 15))
            pygame.draw.line(capa, (115, 96, 96), (x + columna * 22 + 2, y + 2), (x + columna * 22 + 16, y + 2))

    pygame.draw.rect(capa, (104, 86, 91), (PILAR.x - 4, PILAR.y - 6, PILAR.width + 8, 8))
    pygame.draw.line(capa, (154, 123, 112), (PILAR.x - 4, PILAR.y - 6), (PILAR.right + 3, PILAR.y - 6), 2)


def crear_fijo() -> pygame.Surface:

    lienzo = exterior_gato.crear_fijo().copy()
    gato_dialogo.dibujar_iluminacion(lienzo)

    capa = capa_vacia()
    dibujar_pilar(capa)
    pegar_con_contorno(lienzo, capa)

    brillo(lienzo, (X_GATO, 160), 70, (200, 190, 230), 30)

    personajes.dibujar_coraline_chica(lienzo, X_CORALINE, Y_PISO, True)

    # LA BOCA ABIERTA DE CORALINE (UNA "O" OSCURA ENCIMA DE SU SONRISA)
    pygame.draw.rect(lienzo, (120, 50, 60), (X_CORALINE + 9, Y_PISO - 63, 3, 3))

    return lienzo


def dibujar_cola(lienzo: pygame.Surface, tiempo: float) -> None:

    """LA COLA DEL GATO SE SACUDE DE UN LADO AL OTRO, MOLESTA."""

    base = (X_GATO + 16, PILAR.y - 12)
    angulo = math.sin(tiempo * 6) * 0.7
    punta = (base[0] + 8 + int(math.sin(angulo) * 10), base[1] - 8 - int(math.cos(angulo) * 10))

    pygame.draw.line(lienzo, (20, 18, 24), base, punta, 4)


def dibujar_globo(lienzo: pygame.Surface, tiempo: float) -> None:

    """EL GATO DICE "QUE MODALES" (3.5 DE CADA 5 SEGUNDOS)."""

    if tiempo % 5 > 3.5:
        return

    texto = "¡QUÉ MODALES!"
    ancho = detalles_ramas.ancho_letras(texto) + 12
    rect = pygame.Rect(X_GATO - ancho - 6, PILAR.y - 104, ancho, 15)

    detalles_ramas.burbuja(lienzo, rect, (X_GATO - 12, PILAR.y - 64))
    detalles_ramas.letras(lienzo, texto, rect.x + 6, rect.y + 5, detalles_ramas.COLOR_TINTA)


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    exterior_gato.dibujar_luces(lienzo, tiempo)
    dibujar_cola(lienzo, tiempo)
    personajes.dibujar_gato(lienzo, X_GATO, PILAR.y - 6, False, tiempo)
    dibujar_globo(lienzo, tiempo)

    if tiempo % 2 < 1.4:
        detalles_ramas.marca_sorpresa(lienzo, X_CORALINE + 2, Y_PISO - 92)

    mostrar(ventana, lienzo)
