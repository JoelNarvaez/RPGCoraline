"""FONDO DIBUJADO CON CODIGO: A LAS ESCONDIDAS CON LA OTRA MADRE.

El pasillo lila del espejo (espejo_otra_madre.py), con un sillon de terciopelo
junto a la pared. Coraline se escondio detras del respaldo y solo se le ve la
cabeza. La otra madre cuenta con voz muy dulce (los numeros flotan: 8, 9,
10)... y a la cuenta de diez ya esta parada justo detras de ella.
Se usa en cap06_r04.

Lo que se mueve: los numeros de la cuenta aparecen uno por uno (ciclo de
5 s), a Coraline le salen rayitas de susto en el "10" y los botones brillan.
"""


import pygame

from interfaz.fondos.pintura import ANCHO, ALTO, capa_vacia, pegar_con_contorno, mezclar, brillo, orillas_oscuras, mostrar
from interfaz.fondos import espejo_otra_madre
from interfaz.fondos import personajes
from interfaz.fondos import detalles_ramas

Y_PISO = espejo_otra_madre.Y_PISO
SILLON = pygame.Rect(470, 238, 74, 62)
X_CORALINE = 512
Y_CABEZA = SILLON.y - 22            # donde empieza la cabeza de Coraline (asomada)
X_MADRE = 560

TERCIOPELO = (120, 40, 70)

CAPAS = {}


def dibujar_sillon(capa: pygame.Surface) -> None:

    """SILLON DE TERCIOPELO VINO CON RESPALDO ALTO, BRAZOS REDONDOS Y PATITAS DORADAS."""

    pygame.draw.rect(capa, TERCIOPELO, SILLON, border_top_left_radius=16, border_top_right_radius=16)
    pygame.draw.rect(capa, mezclar(TERCIOPELO, (0, 0, 0), 0.25), (SILLON.x + 8, SILLON.y + 10, SILLON.width - 16, 26), 2,
                     border_radius=8)
    for x in (SILLON.x - 4, SILLON.right - 10):
        pygame.draw.rect(capa, mezclar(TERCIOPELO, (255, 255, 255), 0.1), (x, SILLON.y + 30, 14, 28), border_radius=6)
    for x in (SILLON.x + 4, SILLON.right - 8):
        pygame.draw.rect(capa, (200, 160, 80), (x, Y_PISO - 4, 4, 6))


def crear_fijo() -> pygame.Surface:

    lienzo = pygame.Surface((ANCHO, ALTO))

    espejo_otra_madre.dibujar_pasillo(lienzo)
    espejo_otra_madre.dibujar_marco(lienzo)
    espejo_otra_madre.dibujar_vidrio(lienzo)

    capa = capa_vacia()
    personajes.dibujar_otra_madre(capa, X_MADRE, "normal")
    pegar_con_contorno(lienzo, capa)

    # CORALINE AGACHADA DETRAS DEL SILLON: SOLO SE ASOMA SU CABEZA SOBRE EL RESPALDO
    sprite = personajes.sprite_coraline_chica(False)
    lienzo.blit(sprite, (X_CORALINE - sprite.get_width() // 2, Y_CABEZA), (0, 0, sprite.get_width(), SILLON.y + 12 - Y_CABEZA))

    capa = capa_vacia()
    dibujar_sillon(capa)
    pegar_con_contorno(lienzo, capa)

    brillo(lienzo, (538, 106), 70, (255, 220, 170), 50)
    orillas_oscuras(lienzo)

    return lienzo


def dibujar_cuenta(lienzo: pygame.Surface, tiempo: float) -> None:

    """LOS NUMEROS 8, 9 Y 10 SALEN DE LA BOCA DE LA OTRA MADRE Y SUBEN."""

    fase = tiempo % 5
    numeros = ["8", "9", "10"]

    for i, numero in enumerate(numeros):
        inicio = i * 1.1
        if inicio <= fase < inicio + 2.2:
            avance = (fase - inicio) / 2.2
            capa = pygame.Surface((30, 22), pygame.SRCALPHA)
            detalles_ramas.letras(capa, numero, 1, 1, (250, 220, 236, 255), 4 if numero == "10" else 3)
            capa.set_alpha(int(255 * (1 - avance)))
            lienzo.blit(capa, (X_MADRE - 60 + i * 18, 110 - int(avance * 40)))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fijo" not in CAPAS:
        CAPAS["fijo"] = crear_fijo()

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fijo"].copy()

    espejo_otra_madre.dibujar_destello(lienzo, tiempo)
    personajes.dibujar_botones(lienzo, personajes.ojos_otra_madre(X_MADRE), tiempo, False, True)
    dibujar_cuenta(lienzo, tiempo)

    if 2.2 < tiempo % 5 < 4.2:
        detalles_ramas.marca_sorpresa(lienzo, X_CORALINE, Y_CABEZA)

    mostrar(ventana, lienzo)
