"""Recuerdos de Coraline: decisiones que el juego guarda para que cambien cosas más adelante."""

# Lo que se muestra en la pantalla final según los recuerdos de la partida, en este orden.
EPILOGO: dict = {
    "mama_le_creyo": "Le contaste la verdad a tu mamá y, aunque fuera un poquito, te creyó.",
    "rechazo_a_los_ninos": "Corriste a los niños fantasma: tardaron en ayudarte y la mano alcanzó a cruzar.",
    "prometio_a_los_ninos": "Le prometiste a los tres niños encontrar sus almas, y cumpliste.",
    "dejo_los_guantes": "Dejaste los guantes verdes en el otro armario: no te dejaste comprar.",
    "consejo_de_spink": "Hiciste caso a la señorita Spink: no le creíste a quien sonreía demasiado.",
    "aplaudio_la_obra": "Aplaudiste la obra de la otra madre, y los perros del teatro nunca lo olvidaron.",
    "pidio_ver_circo": "Desde el primer día quisiste ver el circo: el anciano te guardó el mejor lugar.",
    "marco_el_pozo": "Los palos que pusiste junto al pozo el primer día te guiaron hasta el final.",
    "se_asomo_al_pozo": "Te asomaste al pozo el primer día: sabías lo hondo que era.",
    "ignoro_a_spink": "Dejaste hablando sola a la señorita Spink, y ella se acordó cuando más la necesitabas.",
    "nombro_al_gato": "Quisiste ponerle nombre al gato. Él nunca lo aceptó, pero se quedó contigo.",
}

# Cuántas líneas del epílogo caben en la pantalla final.
MAXIMO_EPILOGO: int = 4


def tiene_recuerdo(estado: dict, recuerdo: str) -> bool:
    """True si Coraline guardó ese recuerdo. Las partidas guardadas antes de que
    existieran los recuerdos no tienen la lista, y cuentan como vacías."""
    return recuerdo in estado.get("recuerdos", [])


def agregar_recuerdo(estado: dict, recuerdo: str) -> None:
    """Guarda el recuerdo (sin repetirlo)."""
    if "recuerdos" not in estado:
        estado["recuerdos"] = []
    if recuerdo not in estado["recuerdos"]:
        estado["recuerdos"].append(recuerdo)


def con_nombre(texto: str, estado: dict) -> str:
    """Pone el nombre del jugador donde el texto dice {jugador}."""
    nombre: str = estado.get("jugador", "")
    if nombre == "":
        nombre = "viajero"
    return texto.replace("{jugador}", nombre)


def texto_del_nodo(nodo: dict, estado: dict) -> str:
    """El texto de la escena. Si tiene "variantes", usa la primera cuyo recuerdo tenga el jugador.
    Si se llegó con una opción que tiene "puente", esa frase va al principio, para que la
    escena tome en cuenta lo que eligió. Donde dice {jugador} se pone su nombre."""
    texto: str = nodo["texto"]
    if "variantes" in nodo:
        for variante in nodo["variantes"]:
            if tiene_recuerdo(estado, variante["recuerdo"]):
                texto = variante["texto"]
                break
    puente: str = estado.get("puente", "")
    if puente != "":
        texto = puente + " " + texto
    return con_nombre(texto, estado)


def lineas_del_epilogo(estado: dict) -> list:
    """Las frases del epílogo que le tocan a esta partida (máximo MAXIMO_EPILOGO)."""
    lineas: list = []
    for recuerdo in EPILOGO:
        if tiene_recuerdo(estado, recuerdo) and len(lineas) < MAXIMO_EPILOGO:
            lineas.append(EPILOGO[recuerdo])
    return lineas
