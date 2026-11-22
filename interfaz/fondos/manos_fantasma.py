"""FONDO DIBUJADO CON CODIGO: LOS FANTASMAS LE PRESTAN SU FUERZA Y LA PUERTA SE CIERRA.

El salon de verdad (salon_puerta.py, cap. 1), de noche. Coraline empuja la
puerta pequena con todo el cuerpo, pero del otro lado empuja la otra madre:
por la rendija se asoman sus dedos palidos de unas rojas. Coraline les pide
ayuda a los fantasmas y los tres ninos (los de hueco_espejo.py, cap. 7)
aparecen encima de ella: sus manos heladas la atraviesan y se apoyan en la
puerta, brillando. La puerta se cierra de golpe: tiembla todo, salta polvo y
los fantasmas se desvanecen. Se usa en cap11_n05 y en su rama cap11_r05.

Lo que se mueve (ciclo de 6 segundos): la rendija que se abre con los dedos,
los fantasmas que aparecen y brillan, el portazo con su temblor y su polvo,
y la calma despues.
"""

import math

import pygame

from interfaz.fondos.pintura import ANCHO, ALTO
from interfaz.fondos.pintura import COLOR_CONTORNO
from interfaz.fondos.pintura import mezclar, brillo, orillas_oscuras, mostrar
from interfaz.fondos import personajes
from interfaz.fondos import salon_puerta
from interfaz.fondos import hueco_espejo

Y_PISO = salon_puerta.Y_PISO
PUERTA = salon_puerta.PUERTA
X_CORALINE = PUERTA.x - 16

CICLO = 6.0
PORTAZO = 3.4                       # en que segundo del ciclo se cierra la puerta

CAPAS = {}


def crear_fondo() -> pygame.Surface:

    """EL SALON DE NOCHE SIN LA PUERTA (LA PUERTA SE DIBUJA CADA CUADRO PORQUE SE MUEVE)."""

    lienzo = pygame.Surface((ANCHO, ALTO))
    salon_puerta.dibujar_pared(lienzo)
    salon_puerta.dibujar_piso(lienzo)
    salon_puerta.dibujar_cocina(lienzo, False)
    lienzo.fill((130, 150, 180), special_flags=pygame.BLEND_MULT)

    # EL MARCO HUNDIDO Y EL HUECO NEGRO DETRAS DE LA PUERTA
    pygame.draw.rect(lienzo, (18, 38, 42), PUERTA.inflate(8, 6).move(0, -3))
    pygame.draw.rect(lienzo, (4, 4, 8), PUERTA)

    return lienzo


def abierto(tiempo: float) -> int:

    """CUANTOS PIXELES ESTA ABIERTA LA RENDIJA: CRECE DESPACIO Y AL PORTAZO SE CIERRA."""

    fase = tiempo % CICLO
    if fase < PORTAZO - 0.3:
        return int(min(fase / 2.0, 1) * 10)
    if fase < PORTAZO:
        return int((PORTAZO - fase) / 0.3 * 10)
    return 0


def dibujar_puerta(lienzo: pygame.Surface, rendija: int) -> None:

    """LA HOJA DE LA PUERTA, CORRIDA HACIA LA DERECHA SEGUN LA RENDIJA (LA ABREN DESDE EL OTRO LADO)."""

    hoja = pygame.Rect(PUERTA.x + rendija, PUERTA.y, PUERTA.width - rendija, PUERTA.height)
    madera = (70, 64, 70)
    pygame.draw.rect(lienzo, madera, hoja)
    pygame.draw.line(lienzo, (96, 88, 92), (hoja.x + 1, hoja.y + 1), (hoja.x + 1, hoja.bottom - 2))
    tablero = pygame.Rect(hoja.x + 10, hoja.y + 9, max(hoja.width - 20, 4), hoja.height - 20)
    pygame.draw.rect(lienzo, (50, 46, 52), tablero, 1, border_top_left_radius=12, border_top_right_radius=12)
    pygame.draw.circle(lienzo, (130, 116, 80), (hoja.x + 6, hoja.centery), 2)


def dibujar_dedos(lienzo: pygame.Surface, rendija: int, tiempo: float) -> None:

    """LOS DEDOS DE LA OTRA MADRE QUE SE ASOMAN POR LA RENDIJA Y SE AGARRAN DE LA ORILLA."""

    if rendija < 3:
        return

    for k in range(4):
        y = PUERTA.y + 24 + k * 7
        largo = rendija + 2 + int(math.sin(tiempo * 6 + k) * 1.5)
        x = PUERTA.x
        pygame.draw.line(lienzo, personajes.MANO_HUESO, (x, y), (x + largo, y), 2)
        pygame.draw.line(lienzo, personajes.MANO_HUESO_SOMBRA, (x, y + 1), (x + largo, y + 1))
        lienzo.set_at((x + largo, y), personajes.MANO_UNAS)
        lienzo.set_at((x + largo, y + 1), personajes.MANO_UNAS)


def fuerza_fantasmas(tiempo: float) -> float:

    """0 = NO SE VEN, 1 = BRILLAN CON TODO. APARECEN ANTES DEL PORTAZO Y SE DESVANECEN DESPUES."""

    fase = tiempo % CICLO
    if fase < 1.4:
        return 0.0
    if fase < PORTAZO:
        return min(1.0, (fase - 1.4) / 1.2)
    return max(0.0, 1 - (fase - PORTAZO) / 2.0)


def dibujar_fantasmas(lienzo: pygame.Surface, tiempo: float) -> None:

    """LOS TRES NINOS ENCIMA DE CORALINE, CON LOS BRAZOS ESTIRADOS HACIA LA PUERTA."""

    fuerza = fuerza_fantasmas(tiempo)
    if fuerza <= 0:
        return

    alfa = int(fuerza * 170)
    for quien, dx, dy in [("capa", -28, Y_PISO - 104), ("cofia", -10, Y_PISO - 100), ("pequeno", 8, Y_PISO - 92)]:
        hueco_espejo.dibujar_fantasma(lienzo, quien, X_CORALINE + dx, dy, tiempo, alfa)

    # MANOS HELADAS APOYADAS EN LA PUERTA, CON UN BRILLO AZULOSO
    for k, y in enumerate([PUERTA.y + 20, PUERTA.y + 38, PUERTA.y + 54]):
        mano = (PUERTA.x + 4, y)
        brillo(lienzo, mano, 14, (200, 230, 255), int(fuerza * 120))
        pygame.draw.line(lienzo, mezclar(hueco_espejo.COLOR_FANTASMA, (60, 80, 100), 1 - fuerza),
                         (X_CORALINE - 4 + k * 4, y + 6), mano, 2)
        pygame.draw.circle(lienzo, hueco_espejo.COLOR_FANTASMA, mano, 3)


def dibujar_portazo(lienzo: pygame.Surface, tiempo: float) -> None:

    """JUSTO DESPUES DEL PORTAZO: RAYAS DE GOLPE Y POLVO QUE SALTA DEL MARCO."""

    fase = tiempo % CICLO - PORTAZO
    if fase < 0 or fase > 0.9:
        return

    for k in range(6):
        angulo = -math.pi / 2 + (k - 2.5) * 0.45
        inicio = (PUERTA.centerx + int(math.cos(angulo) * 34), PUERTA.y + 10 + int(math.sin(angulo) * 20))
        fin = (inicio[0] + int(math.cos(angulo) * (6 + fase * 16)), inicio[1] + int(math.sin(angulo) * (6 + fase * 16)))
        pygame.draw.line(lienzo, (240, 240, 230), inicio, fin)

    for k in range(10):
        x = PUERTA.x - 6 + (k * 13) % (PUERTA.width + 12)
        y = PUERTA.bottom - int(fase * 20) - (k * 7) % 10
        lienzo.set_at((x, y), (190, 200, 196))


def dibujar_coraline(lienzo: pygame.Surface, tiempo: float) -> None:

    """CORALINE INCLINADA CONTRA LA PUERTA, EMPUJANDO CON LAS DOS MANOS."""

    sprite = personajes.sprite_coraline_chica(True)
    inclinada = pygame.transform.rotate(sprite, -10)
    esfuerzo = int(math.sin(tiempo * 20) * 1) if (tiempo % CICLO) < PORTAZO else 0

    sombra = pygame.Surface((44, 8), pygame.SRCALPHA)
    pygame.draw.ellipse(sombra, (0, 0, 0, 110), sombra.get_rect())
    lienzo.blit(sombra, (X_CORALINE - 24, Y_PISO - 4))
    lienzo.blit(inclinada, (X_CORALINE - inclinada.get_width() // 2 + esfuerzo, Y_PISO - inclinada.get_height()))


def dibujar(ventana: pygame.Surface) -> None:

    """DIBUJA LA ESCENA COMPLETA EN LA VENTANA DEL JUEGO."""

    if "fondo" not in CAPAS:
        CAPAS["fondo"] = crear_fondo()
        orillas = pygame.Surface((ANCHO, ALTO), pygame.SRCALPHA)
        orillas_oscuras(orillas)
        CAPAS["orillas"] = orillas

    tiempo = pygame.time.get_ticks() / 1000

    lienzo = CAPAS["fondo"].copy()
    rendija = abierto(tiempo)

    dibujar_dedos(lienzo, rendija, tiempo)
    dibujar_puerta(lienzo, rendija)
    dibujar_coraline(lienzo, tiempo)
    dibujar_fantasmas(lienzo, tiempo)
    dibujar_portazo(lienzo, tiempo)
    lienzo.blit(CAPAS["orillas"], (0, 0))

    # EL PORTAZO SACUDE TODA LA ESCENA UN INSTANTE
    fase = tiempo % CICLO - PORTAZO
    if 0 <= fase < 0.25:
        movido = lienzo.copy()
        lienzo.fill((0, 0, 0))
        lienzo.blit(movido, (int(math.sin(fase * 90) * 3), 0))

    mostrar(ventana, lienzo)
