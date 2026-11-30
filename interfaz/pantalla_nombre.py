"""PANTALLA PARA ESCRIBIR EL NOMBRE DEL JUGADOR AL EMPEZAR UNA PARTIDA NUEVA."""

import math
import random

import pygame

import config
from juego import motor
from juego import partida
from interfaz import dibujo
from interfaz import pantalla_juego

CAJA = pygame.Rect(config.ANCHO // 2 - 230, 330, 460, 64)
COLOR_CAJA = (24, 22, 44)
COLOR_BORDE = (155, 127, 70)
COLOR_ERROR = (230, 110, 110)


def iniciar(contexto: dict) -> None:
    """Se llama al elegir "Nueva partida"."""
    contexto["estado"] = partida.nuevo_estado()
    contexto["nombre_escrito"] = ""
    contexto["error_nombre"] = ""
    contexto["tiempo_nombre"] = 0.0
    if "polvo_nombre" not in contexto:
        polvo: list = []
        for i in range(60):
            polvo.append([random.uniform(0, config.ANCHO), random.uniform(0, config.ALTO),
                          random.uniform(4, 14), random.uniform(0, 6.28)])
        contexto["polvo_nombre"] = polvo


def confirmar(contexto: dict) -> str:
    """Valida el nombre. Si sirve, empieza la partida; si no, avisa y lo vuelve a pedir."""
    error: str = partida.validar_nombre(contexto["nombre_escrito"])
    if error != "":
        contexto["error_nombre"] = error
        return ""
    contexto["estado"]["jugador"] = contexto["nombre_escrito"].strip().title()
    pantalla_juego.preparar_nodo(contexto)
    if motor.es_final(motor.nodo_actual(contexto["estado"], contexto["nodos"])):
        return "final"
    return "juego"


def manejar_evento(evento: pygame.event.Event, contexto: dict) -> str:
    if evento.type == pygame.TEXTINPUT:
        # SE GUARDA LO QUE ESCRIBE, SIN PASARSE DEL LARGO MAXIMO
        if len(contexto["nombre_escrito"]) < partida.LARGO_MAXIMO_NOMBRE:
            contexto["nombre_escrito"] = contexto["nombre_escrito"] + evento.text
        contexto["error_nombre"] = ""

    elif evento.type == pygame.KEYDOWN:
        if evento.key == pygame.K_BACKSPACE:
            contexto["nombre_escrito"] = contexto["nombre_escrito"][:-1]
            contexto["error_nombre"] = ""
        elif evento.key in [pygame.K_RETURN, pygame.K_KP_ENTER]:
            return confirmar(contexto)
        elif evento.key == pygame.K_ESCAPE:
            contexto["estado"] = None
            return "menu"

    elif evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:
        if boton_empezar().collidepoint(evento.pos):
            return confirmar(contexto)

    return ""


def actualizar(contexto: dict, dt: float) -> None:
    contexto["tiempo_nombre"] = contexto["tiempo_nombre"] + dt
    for mota in contexto["polvo_nombre"]:
        mota[1] = mota[1] - mota[2] * dt
        if mota[1] < -5:
            mota[1] = config.ALTO + 5
            mota[0] = random.uniform(0, config.ANCHO)


def boton_empezar() -> pygame.Rect:
    return pygame.Rect(config.ANCHO // 2 - 110, CAJA.bottom + 70, 220, 50)


def dibujar(ventana: pygame.Surface, contexto: dict) -> None:
    fuentes: dict = contexto["fuentes"]
    tiempo: float = contexto["tiempo_nombre"]
    centro: int = config.ANCHO // 2

    ventana.fill((8, 13, 26))

    # POLVO DORADO QUE SUBE DESPACIO
    for mota in contexto["polvo_nombre"]:
        brillo: int = int(120 + 80 * (math.sin(tiempo * 2 + mota[3]) + 1) / 2)
        pygame.draw.circle(ventana, (brillo, int(brillo * 0.85), int(brillo * 0.5)), (int(mota[0]), int(mota[1])), 2)

    # LA PUERTA PEQUENA, DIBUJADA CON FORMAS, QUE SE ENTREABRE CON LUZ
    puerta = pygame.Rect(centro - 45, 70, 90, 150)
    pygame.draw.rect(ventana, (70, 44, 30), puerta, border_top_left_radius=45, border_top_right_radius=45)
    pygame.draw.rect(ventana, (40, 24, 16), puerta, 3, border_top_left_radius=45, border_top_right_radius=45)
    abierta: int = int(10 + 6 * math.sin(tiempo * 1.3))
    luz = pygame.Surface((abierta, puerta.height - 30), pygame.SRCALPHA)
    luz.fill((255, 214, 140, 150))
    ventana.blit(luz, (puerta.right - abierta - 6, puerta.y + 24))
    pygame.draw.circle(ventana, (200, 170, 90), (puerta.x + 18, puerta.centery + 10), 5)

    dibujo.dibujar_texto_centrado(ventana, "Antes de cruzar la puerta...", fuentes["titulo_palace"],
                                  (225, 210, 165), centro, 244)
    dibujo.dibujar_texto_centrado(ventana, "¿CÓMO TE LLAMAS?", fuentes["pequena"], (195, 175, 115), centro, 305)

    # CAJA DEL NOMBRE CON CURSOR QUE PARPADEA
    pygame.draw.rect(ventana, COLOR_CAJA, CAJA, border_radius=12)
    color_borde: tuple = COLOR_BORDE
    if contexto["error_nombre"] != "":
        color_borde = COLOR_ERROR
    pygame.draw.rect(ventana, color_borde, CAJA, 2, border_radius=12)
    texto: str = contexto["nombre_escrito"]
    if int(tiempo * 2) % 2 == 0:
        texto = texto + "|"
    dibujo.dibujar_texto_centrado(ventana, texto, fuentes["titulo_palace"], (240, 232, 210), centro,
                                  CAJA.centery - fuentes["titulo_palace"].get_height() // 2)

    if contexto["error_nombre"] != "":
        dibujo.dibujar_texto_centrado(ventana, contexto["error_nombre"], fuentes["pequena"], COLOR_ERROR,
                                      centro, CAJA.bottom + 28)
    else:
        dibujo.dibujar_texto_centrado(ventana, "De 2 a 12 letras", fuentes["pequena"], config.COLOR_TENUE,
                                      centro, CAJA.bottom + 28)

    # BOTON EMPEZAR
    boton = boton_empezar()
    sobre: bool = boton.collidepoint(pygame.mouse.get_pos())
    color_boton: tuple = config.COLOR_BOTON
    if sobre:
        color_boton = config.COLOR_BOTON_SOBRE
    pygame.draw.rect(ventana, color_boton, boton, border_radius=10)
    pygame.draw.rect(ventana, COLOR_BORDE, boton, 1, border_radius=10)
    dibujo.dibujar_texto_centrado(ventana, "Empezar  (Enter)", fuentes["opcion"], (240, 232, 210),
                                  centro, boton.centery - fuentes["opcion"].get_height() // 2)
    dibujo.dibujar_texto_centrado(ventana, "Esc para volver al menú", fuentes["pequena"], config.COLOR_TENUE,
                                  centro, config.ALTO - 40)
