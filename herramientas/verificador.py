"""Revisa que el árbol de la historia esté completo y sin errores."""

import os

import pygame

import config
import main as juego_principal
from juego import motor
from juego import partida
from juego import estadisticas
from juego import recuerdos
from interfaz import disenos
from interfaz import fondos
from interfaz import musica
from interfaz import pantalla_juego

TOTAL_DECISIONES: int = 300
DECISIONES_CANONICAS: int = 70
TIPOS_MINIJUEGO: list = ["clic", "arrastrar", "buscar", "esquivar", "presionar", "recorrido", "taza_te", "llave_puerta",
                              "canicas_piedra", "escalera_sotano"]


# Los finales que puede elegir motor.elegir_final() desde el nodo "desenlace"
FINALES_DEL_DESENLACE: list = ["final_canonico", "final_bueno", "final_pesadillas", "final_familia",
                               "final_fantasmas", "final_circo"]


def destinos_de(nodo: dict) -> list:
    """Todos los nodos a los que se puede ir desde este: por sus opciones o por su minijuego."""
    destinos: list = []
    for opcion in nodo["opciones"]:
        destinos.append(opcion["destino"])
    if motor.es_minijuego(nodo):
        destinos.append(nodo["minijuego"]["exito"]["destino"])
        destinos.append(nodo["minijuego"]["fallo"]["destino"])
    if motor.es_revision(nodo):
        destinos.append(nodo["revision"]["si_cumple"])
        destinos.append(nodo["revision"]["si_no"])
    if motor.es_desenlace(nodo):
        for final in FINALES_DEL_DESENLACE:
            destinos.append(final)
    return destinos


def revisar_repetidos(errores: list) -> None:
    """Busca nombres de nodo repetidos. Se leen los archivos uno por uno porque
    en cargar_historia un nodo repetido borra al otro sin avisar."""
    visto_en: dict = {}   # nombre de nodo -> archivo donde apareció primero
    for ruta in motor.archivos_de_historia(config.RUTA_HISTORIA):
        archivo: str = os.path.basename(ruta)
        datos: dict = motor.cargar_archivo(ruta)
        for nombre in datos["nodos"]:
            if nombre in visto_en:
                errores.append(nombre + ": repetido en " + visto_en[nombre] + " y " + archivo)
            else:
                visto_en[nombre] = archivo


def revisar_nodos(nodos: dict, errores: list) -> None:
    """Revisiones que se hacen nodo por nodo."""
    for nombre in nodos:
        nodo: dict = nodos[nombre]
        opciones: list = nodo["opciones"]

        automatico: bool = motor.es_revision(nodo) or motor.es_desenlace(nodo)
        if len(opciones) == 0 and not motor.es_final(nodo) and not motor.es_minijuego(nodo) and not automatico:
            errores.append(nombre + ": no tiene opciones y no es final (el jugador se atora)")

        if len(opciones) > config.MAXIMO_OPCIONES:
            errores.append(nombre + ": tiene " + str(len(opciones)) + " opciones (máximo "
                           + str(config.MAXIMO_OPCIONES) + ")")

        if len(nodo["texto"]) > config.MAXIMO_LETRAS_TEXTO:
            errores.append(nombre + ": el texto tiene " + str(len(nodo["texto"])) + " letras (máximo "
                           + str(config.MAXIMO_LETRAS_TEXTO) + ")")

        if len(opciones) > 0:
            tiene_opcion_libre: bool = False
            for opcion in opciones:
                if "requiere" not in opcion:
                    tiene_opcion_libre = True
            if not tiene_opcion_libre:
                errores.append(nombre + ": todas sus opciones tienen \"requiere\" (el jugador se puede atorar)")

        for destino in destinos_de(nodo):
            if destino not in nodos:
                errores.append(nombre + ": tiene un destino \"" + destino + "\" que no existe")

        if (motor.es_revision(nodo) and "recuerdo" not in nodo["revision"]
                and nodo["revision"]["estadistica"] not in estadisticas.ESTADISTICAS_INICIALES):
            errores.append(nombre + ": la revisión usa la estadística \"" + nodo["revision"]["estadistica"]
                           + "\", que no existe")

        if motor.es_minijuego(nodo) and nodo["minijuego"]["tipo"] not in TIPOS_MINIJUEGO:
            errores.append(nombre + ": el minijuego \"" + nodo["minijuego"]["tipo"] + "\" no existe")

        if "fondo" in nodo and nodo["fondo"] not in fondos.FONDOS:
            errores.append(nombre + ": no existe el fondo dibujado \"" + nodo["fondo"] + "\"")

        if "musica" in nodo and nodo["musica"] not in musica.PISTAS:
            errores.append(nombre + ": la música \"" + nodo["musica"] + "\" no existe")

        if "imagen" in nodo:
            ruta_imagen: str = os.path.join(config.RUTA_IMAGENES, nodo["imagen"])
            if not os.path.exists(ruta_imagen):
                errores.append(nombre + ": no existe la imagen " + nodo["imagen"])


PUENTES_QUE_LLEGAN: dict = {}


def juntar_puentes(nodos: dict) -> None:
    """Junta, por escena, las frases puente de las opciones que llevan a ella."""
    for nombre in nodos:
        for opcion in nodos[nombre]["opciones"]:
            if "puente" in opcion:
                PUENTES_QUE_LLEGAN.setdefault(opcion["destino"], []).append(opcion["puente"])


def revisar_pantalla(nodos: dict, errores: list) -> None:
    """Revisa que cada nodo use un diseño que existe y que su texto quepa en él."""
    pygame.font.init()
    fuentes: dict = juego_principal.crear_contexto()["fuentes"]
    for nombre in nodos:
        nodo: dict = nodos[nombre]
        if motor.es_final(nodo):
            continue   # los finales tienen su propia pantalla
        if motor.es_revision(nodo) or motor.es_desenlace(nodo):
            continue   # no se muestran: deciden solos a dónde se sigue
        if nodo.get("diseno", disenos.POR_DEFECTO) not in disenos.DISENOS:
            errores.append(nombre + ": el diseño \"" + nodo["diseno"] + "\" no existe")
            continue
        maximo: int = disenos.del_nodo(nodo).maximo_lineas(fuentes)
        textos: list = [nodo["texto"]]
        for variante in nodo.get("variantes", []):
            textos.append(variante["texto"])
        # TAMBIEN CON CADA FRASE PUENTE DE LAS OPCIONES QUE LLEGAN AQUI
        originales: list = list(textos)
        for puente in PUENTES_QUE_LLEGAN.get(nombre, []):
            for texto in originales:
                textos.append(puente + " " + texto)
        for texto in textos:
            # SE MIDE CON EL NOMBRE DE JUGADOR MAS LARGO QUE SE PUEDE ESCRIBIR
            texto = texto.replace("{jugador}", "M" * partida.LARGO_MAXIMO_NOMBRE)
            renglones: int = len(pantalla_juego.lineas_del_nodo(nodo, fuentes, texto))
            if renglones > maximo:
                errores.append(nombre + ": un texto ocupa " + str(renglones) + " renglones y en su diseño caben "
                               + str(maximo) + " (acórtalo o pártelo en dos nodos)")


def revisar_alcanzables(nodos: dict, errores: list) -> None:
    """Recorre el árbol desde el nodo inicial y avisa de los nodos a los que nadie llega."""
    if partida.NODO_INICIAL not in nodos:
        errores.append("No existe el nodo inicial " + partida.NODO_INICIAL)
        return

    alcanzados: list = [partida.NODO_INICIAL]
    pendientes: list = [partida.NODO_INICIAL]
    while len(pendientes) > 0:
        nombre: str = pendientes.pop()
        for destino in destinos_de(nodos[nombre]):
            if destino in nodos and destino not in alcanzados:
                alcanzados.append(destino)
                pendientes.append(destino)

    for nombre in nodos:
        if nombre not in alcanzados:
            errores.append(nombre + ": ninguna opción lleva a este nodo (inalcanzable)")


def revisar_recuerdos(nodos: dict, errores: list) -> None:
    """Avisa si un recuerdo se usa (variante, requiere, revisión) pero ninguna opción lo guarda,
    o si una variante es demasiado larga."""
    guardados: list = []
    usados: list = []
    for nombre in nodos:
        nodo: dict = nodos[nombre]
        resultados: list = list(nodo["opciones"])
        if motor.es_minijuego(nodo):
            resultados.append(nodo["minijuego"]["exito"])
            resultados.append(nodo["minijuego"]["fallo"])
        for opcion in resultados:
            for recuerdo in opcion.get("efectos", {}).get("recordar", []):
                guardados.append(recuerdo)
            for recuerdo in opcion.get("requiere", {}).get("recuerdos", []):
                usados.append([nombre, recuerdo])
        for variante in nodo.get("variantes", []):
            usados.append([nombre, variante["recuerdo"]])
            if len(variante["texto"]) > config.MAXIMO_LETRAS_TEXTO:
                errores.append(nombre + ": una variante tiene " + str(len(variante["texto"])) + " letras (máximo "
                               + str(config.MAXIMO_LETRAS_TEXTO) + ")")
        if motor.es_revision(nodo) and "recuerdo" in nodo["revision"]:
            usados.append([nombre, nodo["revision"]["recuerdo"]])
    for uso in usados:
        if uso[1] not in guardados:
            errores.append(uso[0] + ": usa el recuerdo \"" + uso[1] + "\", pero ninguna opción lo guarda")
    for recuerdo in recuerdos.EPILOGO:
        if recuerdo not in guardados:
            errores.append("recuerdos.EPILOGO: \"" + recuerdo + "\" no lo guarda ninguna opción")


def contar_decisiones(nodos: dict) -> list:
    """Regresa [total de decisiones, decisiones canónicas]."""
    total: int = 0
    canonicas: int = 0
    for nombre in nodos:
        nodo: dict = nodos[nombre]
        if len(nodo["opciones"]) >= 2:
            total = total + 1
            if nodo["canonico"]:
                canonicas = canonicas + 1
    return [total, canonicas]


def main() -> None:
    nodos: dict = motor.cargar_historia(config.RUTA_HISTORIA)
    errores: list = []

    revisar_repetidos(errores)
    revisar_nodos(nodos, errores)
    juntar_puentes(nodos)
    revisar_pantalla(nodos, errores)
    revisar_alcanzables(nodos, errores)
    revisar_recuerdos(nodos, errores)
    for pista in musica.PISTAS:
        if not os.path.exists(os.path.join(config.RUTA_SONIDOS, pista + ".wav")):
            errores.append("Falta la música recursos/sonidos/" + pista + ".wav (python -m herramientas.generar_musica)")
    conteo: list = contar_decisiones(nodos)

    print("=== Verificador de la historia ===")
    print("Nodos cargados:       ", len(nodos))
    print("Decisiones:           ", conteo[0], "(mínimo", str(TOTAL_DECISIONES) + ")")
    print("Decisiones canónicas: ", conteo[1], "(mínimo", str(DECISIONES_CANONICAS) + ")")
    minijuegos: int = 0
    for nombre in nodos:
        if motor.es_minijuego(nodos[nombre]):
            minijuegos = minijuegos + 1
    print("Minijuegos:           ", minijuegos)
    if conteo[0] < TOTAL_DECISIONES:
        errores.append("Faltan decisiones: hay " + str(conteo[0]) + " y el mínimo es " + str(TOTAL_DECISIONES))
    if conteo[1] < DECISIONES_CANONICAS:
        errores.append("Faltan decisiones canónicas: hay " + str(conteo[1]) + " y el mínimo es "
                       + str(DECISIONES_CANONICAS))
    print()
    if len(errores) == 0:
        print("Sin errores.")
    else:
        print("Errores encontrados:", len(errores))
        for error in errores:
            print("  -", error)


if __name__ == "__main__":
    main()
