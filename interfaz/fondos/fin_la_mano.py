"""FONDO DEL FINAL MALO: LA PUERTA SE ABRE SOLA."""

import math

import pygame

from interfaz.fondos.pintura import mostrar, brillo
from interfaz.fondos import casa_ramas
from interfaz.fondos import personajes
from interfaz.fondos import pozo_ramas
from interfaz.fondos import fin_partes

PUERTA = pygame.Rect(466, 208, 58, 84)
Y_PISO = 292
SILLON_X = 384
LAMPARA = (300, 186)
CICLO = 9

CAPAS = {}


def crear_fijo() -> pygame.Surface:

    lienzo = casa_ramas.salon_noche().copy()
    fin_partes.velo(lienzo, (6, 10, 24, 70))
    return lienzo


def dibujar_puerta_abierta(lienzo: pygame.Surface, abierta: float) -> None:

    """UNA RENDIJA NEGRA QUE CRECE EN LA PUERTA, CON LUZ FRIA QUE SE DERRAMA EN EL PISO."""

    ancho = int(abierta * (PUERTA.width - 8))
    if ancho <= 0:
        return
    pygame.draw.rect(lienzo, (8, 10, 20), (PUERTA.right - 4 - ancho, PUERTA.y + 4, ancho, PUERTA.height - 4))
    fin_partes.cono_de_luz(lienzo, (PUERTA.right - 4 - ancho // 2, PUERTA.bottom - 30),
                           (PUERTA.centerx - 30, Y_PISO + 24), 40 + ancho * 2, (150, 200, 255), int(60 * abierta))


def dibujar_olor(lienzo: pygame.Surface, tiempo: float, abierta: float) -> None:

    """EL OLOR A POLLO ASADO QUE SALE DE LA RENDIJA: RAYITAS QUE ONDULAN."""

    if abierta < 0.4:
        return
    for k in range(3):
        fase = (tiempo * 0.5 + k / 3) % 1
        x0 = PUERTA.right - 10 - k * 6
        y0 = PUERTA.y + 30 - int(fase * 30)
        for i in range(10):
            x = x0 - i * 2
            y = y0 + int(math.sin(tiempo * 4 + i * 0.6 + k) * 2)
            lienzo.set_at((x, y), (230, 170, 110))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000
    fase = (tiempo % CICLO) / CICLO
    lienzo = CAPAS["fijo"].copy()

    temblor = 0.8 + 0.2 * math.sin(tiempo * 13) * math.sin(tiempo * 3)
    brillo(lienzo, LAMPARA, int(70 * temblor), (255, 210, 140), int(40 * temblor))

    abierta = min(1.0, fase * 2.5)
    dibujar_puerta_abierta(lienzo, abierta)
    dibujar_olor(lienzo, tiempo, abierta)

    # LA MANO SALE DE LA PUERTA CON LA LLAVE Y CORRE HASTA DEBAJO DEL SILLON
    if 0.35 < fase < 0.9:
        avance = (fase - 0.35) / 0.55
        x = int(PUERTA.centerx - avance * (PUERTA.centerx - SILLON_X))
        personajes.dibujar_mano_otra_madre(lienzo, x, Y_PISO + 6, False, tiempo)
        pozo_ramas.llave(lienzo, (x + 12, Y_PISO - 6), 0.6 + math.sin(tiempo * 12) * 0.2, 12)

    mostrar(ventana, lienzo)
