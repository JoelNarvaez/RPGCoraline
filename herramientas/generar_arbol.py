"""Genera docs/arbol_decisiones.html: el árbol de decisiones de todo el juego, dibujado como diagrama."""

import html
import json
import os

import config
from juego import motor
from juego import inventario
from juego import estadisticas
from interfaz import pantalla_final

RUTA_SALIDA: str = os.path.join(config.CARPETA_BASE, "docs", "arbol_decisiones.html")


def limpiar(texto: str) -> str:
    return str(texto).replace("{jugador}", "(nombre del jugador)")


def e(texto: str) -> str:
    return html.escape(limpiar(texto))


def tipo_de_nodo(nodo: dict) -> str:
    if motor.es_final(nodo):
        return "final-" + nodo["final"]
    if motor.es_revision(nodo) or motor.es_desenlace(nodo):
        return "revision"
    if motor.es_minijuego(nodo):
        return "minijuego"
    if nodo.get("canonico", False):
        return "libro"
    return "rama"


def etiquetas(opcion: dict) -> str:
    """Las fichitas de una opción (en HTML): efectos, lo que pide y lo que recuerda."""
    partes: list = []
    efectos: dict = opcion.get("efectos", {})
    for nombre, cantidad in efectos.get("estadisticas", {}).items():
        signo: str = "+" if cantidad > 0 else ""
        clase: str = "sube" if cantidad > 0 else "baja"
        partes.append('<span class="ficha ' + clase + '">' + signo + str(cantidad) + " "
                      + e(inventario.nombre_para_mostrar(nombre)) + "</span>")
    for objeto in efectos.get("agregar_objetos", []):
        partes.append('<span class="ficha objeto">+ ' + e(inventario.nombre_para_mostrar(objeto)) + "</span>")
    for objeto in efectos.get("quitar_objetos", []):
        partes.append('<span class="ficha objeto">− ' + e(inventario.nombre_para_mostrar(objeto)) + "</span>")
    for recuerdo in efectos.get("recordar", []):
        partes.append('<span class="ficha recuerdo">recuerda: ' + e(recuerdo.replace("_", " ")) + "</span>")
    requiere: dict = opcion.get("requiere", {})
    for objeto in requiere.get("objetos", []):
        partes.append('<span class="ficha pide">pide ' + e(inventario.nombre_para_mostrar(objeto)) + "</span>")
    for nombre, minimo in requiere.get("estadisticas", {}).items():
        partes.append('<span class="ficha pide">pide ' + e(inventario.nombre_para_mostrar(nombre)) + " ≥ "
                      + str(minimo) + "</span>")
    for recuerdo in requiere.get("recuerdos", []):
        partes.append('<span class="ficha pide">pide recuerdo: ' + e(recuerdo.replace("_", " ")) + "</span>")
    if opcion.get("canonica", False):
        partes.append('<span class="ficha libro">del libro</span>')
    return " ".join(partes)


def salida(destino: str, texto: str, fichas: str, canonica: bool, puente: str) -> dict:
    return {"destino": destino, "texto": limpiar(texto), "fichas": fichas, "canonica": canonica,
            "puente": limpiar(puente)}


def salidas_de_nodo(nombre: str, nodo: dict) -> list:
    """A dónde puede seguir una escena: sus opciones, o los resultados de su revisión o minijuego.
    La salida "canonica" es la que sigue la ruta del libro (va al centro del árbol)."""
    salidas: list = []
    if motor.es_revision(nodo):
        revision: dict = nodo["revision"]
        if "recuerdo" in revision:
            condicion: str = "si recuerda «" + revision["recuerdo"].replace("_", " ") + "»"
        else:
            condicion = ("si " + inventario.nombre_para_mostrar(revision["estadistica"]) + " ≥ "
                         + str(revision["minimo"]))
        salidas.append(salida(revision["si_cumple"], "✔ " + condicion, "", False, ""))
        salidas.append(salida(revision["si_no"], "✘ si no", "", True, ""))
    if motor.es_minijuego(nodo):
        minijuego: dict = nodo["minijuego"]
        for resultado, texto in [("exito", "🎮 gana el minijuego"), ("fallo", "🎮 pierde el minijuego")]:
            destino: str = minijuego[resultado]["destino"]
            if destino == nombre:
                texto = texto + " (lo vuelve a intentar)"
            salidas.append(salida(destino, texto, etiquetas(minijuego[resultado]), resultado == "exito", ""))
    for opcion in nodo["opciones"]:
        salidas.append(salida(opcion["destino"], opcion["texto"], etiquetas(opcion),
                              opcion.get("canonica", False), opcion.get("puente", "")))
    return salidas


def salidas_del_desenlace() -> list:
    """Las condiciones de motor.elegir_final(), en el mismo orden en que las revisa."""
    return [
        salida("final_pesadillas", "1. cordura ≤ " + str(estadisticas.CORDURA_FINAL_PESADILLAS), "", False, ""),
        salida("final_fantasmas", "2. recuerdo «rechazo a los niños»", "", False, ""),
        salida("final_familia", "3. recuerdo «mamá le creyó» y cordura ≥ "
               + str(estadisticas.CORDURA_FINAL_FAMILIA), "", False, ""),
        salida("final_bueno", "4. cordura ≥ " + str(estadisticas.CORDURA_FINAL_BUENO)
               + " y confianza del gato ≥ " + str(estadisticas.GATO_FINAL_BUENO), "", False, ""),
        salida("final_circo", "5. recuerdo «pidió ver circo»", "", False, ""),
        salida("final_canonico", "6. si no se cumple nada de lo anterior", "", True, ""),
    ]


def ruta_del_libro(nodos: dict) -> list:
    """Las escenas del libro en orden, siguiendo siempre la opción canónica."""
    ruta: list = []
    nombre: str = "cap01_n01"
    while nombre in nodos and nombre not in ruta and not motor.es_final(nodos[nombre]):
        ruta.append(nombre)
        nodo: dict = nodos[nombre]
        if motor.es_minijuego(nodo):
            nombre = nodo["minijuego"]["exito"]["destino"]
        elif motor.es_desenlace(nodo):
            break
        else:
            nombre = [o for o in nodo["opciones"] if o.get("canonica")][0]["destino"]
        # LAS REVISIONES NO SON ESCENAS: EN LA RUTA DEL LIBRO SE SIGUE COMO SI NO SE CUMPLIERAN
        while nombre in nodos and motor.es_revision(nodos[nombre]):
            nombre = nodos[nombre]["revision"]["si_no"]
    return ruta


def main() -> None:
    nodos: dict = motor.cargar_historia(config.RUTA_HISTORIA)
    capitulos: dict = motor.cargar_capitulos(config.RUTA_HISTORIA)
    ruta: list = ruta_del_libro(nodos)
    ruta.append("final_canonico")

    decisiones: int = 0
    for nodo in nodos.values():
        if len(nodo["opciones"]) >= 2:
            decisiones = decisiones + 1
    finales: list = pantalla_final.todos_los_finales(nodos)

    # LO QUE NECESITA LA PAGINA DE CADA ESCENA
    datos_nodos: dict = {}
    for nombre, nodo in nodos.items():
        if nombre.startswith("cap"):
            seccion: str = nombre.split("_")[0]
            codigo: str = nombre.split("_")[1]
        else:
            seccion = "fin"
            codigo = "?" if motor.es_desenlace(nodo) else ""
        if motor.es_desenlace(nodo):
            titulo: str = "El final según lo acumulado"
            salidas: list = salidas_del_desenlace()
        else:
            titulo = nodo.get("titulo_final", nodo.get("titulo_escena", ""))
            salidas = salidas_de_nodo(nombre, nodo)
        datos_nodos[nombre] = {"seccion": seccion, "codigo": codigo, "tipo": tipo_de_nodo(nodo),
                               "titulo": limpiar(titulo), "texto": limpiar(nodo["texto"]), "salidas": salidas}

    secciones: list = []
    for numero in range(1, 14):
        capitulo: str = "cap%02d" % numero
        secciones.append({"id": capitulo, "nombre": "Capítulo " + str(numero),
                          "titulo": capitulos.get(capitulo, {}).get("titulo", ""), "raiz": capitulo + "_n01"})
    secciones.append({"id": "fin", "nombre": "Desenlace", "titulo": "Los " + str(len(finales)) + " finales",
                      "raiz": "desenlace"})

    datos: dict = {"nodos": datos_nodos, "secciones": secciones, "ruta": ruta}
    # "</" SE ESCAPA PARA QUE NINGUN TEXTO PUEDA CERRAR LA ETIQUETA <script>
    texto_datos: str = json.dumps(datos, ensure_ascii=False).replace("</", "<\\/")

    resumen: str = (str(len(nodos)) + " escenas · " + str(decisiones) + " decisiones · " + str(len(finales))
                    + " finales · ruta del libro de " + str(len(ruta)) + " escenas")
    pagina: str = PLANTILLA.replace("{{RESUMEN}}", e(resumen)).replace("{{DATOS}}", texto_datos)
    with open(RUTA_SALIDA, "w", encoding="utf-8") as archivo:
        archivo.write(pagina)
    print("Árbol generado: " + RUTA_SALIDA)
    print(resumen)


PLANTILLA: str = """<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Árbol de decisiones · Coraline</title>
<style>
* { box-sizing: border-box; }
/* PALETA DEL JUEGO (config.py) EN CLARO: LILA PALIDO, DORADO DEL IMPERMEABLE, AZUL DEL CABELLO DE CORALINE */
:root {
  --noche: #f6f3fb; --puntos: #ddd6ec; --panel: #ffffff; --boton: #ffffff; --borde: #e1daee; --borde-fuerte: #b9aee0;
  --texto: #2a2545; --tenue: #857d9e; --dorado: #d29a22; --cabello: #3f74c9; --cabello-claro: #2f62b3;
  --lila: #9a88d0; --lila-claro: #6a58a8; --naranja: #d9822b; --aqua: #4aa3a3;
  --bueno: #4fae6a; --malo: #c94848; --agridulce: #9a78c0;
}
html, body { height: 100%; margin: 0; }
body { color: var(--texto); font: 14px "Segoe UI", Arial, sans-serif; overflow: hidden;
  background: var(--noche) radial-gradient(var(--puntos) 1px, transparent 1px) 0 0 / 24px 24px; }
#lienzo { position: fixed; inset: 0; overflow: hidden; }
#lienzo svg { width: 100%; height: 100%; display: block; cursor: grab; touch-action: none; user-select: none; }
#lienzo svg:active { cursor: grabbing; }

/* PANELES FLOTANTES SOBRE EL DIAGRAMA */
.panel { position: fixed; z-index: 2; background: rgba(255,255,255,.95); border: 1px solid var(--borde); border-radius: 12px;
  box-shadow: 0 4px 16px rgba(60,40,110,.08); }
.encabezado { top: 14px; left: 14px; padding: 12px 14px; max-width: calc(100% - 28px); }
.encabezado h1 { font-size: 16px; margin: 0; color: var(--cabello); letter-spacing: .2px; }
.encabezado .resumen { color: var(--tenue); font-size: 11.5px; margin: 2px 0 10px; }
.navegacion { display: flex; gap: 6px; }
.navegacion select, .navegacion button, .zoom button { font: 13px "Segoe UI", Arial, sans-serif; height: 32px;
  border: 1px solid var(--borde); border-radius: 8px; background: var(--boton); color: var(--texto); cursor: pointer;
  transition: background .15s, border-color .15s; }
.navegacion select { padding: 0 10px; min-width: 0; max-width: 280px; }
.navegacion button { width: 32px; }
.navegacion button:hover, .zoom button:hover, .navegacion select:hover { background: #f1edfa; border-color: var(--borde-fuerte); }
.zoom { right: 14px; bottom: 14px; display: flex; padding: 5px; gap: 5px; }
.zoom button { min-width: 32px; padding: 0 10px; }
.leyenda { left: 14px; bottom: 14px; padding: 10px 14px; font-size: 11.5px; color: #5a5275; display: grid;
  grid-template-columns: auto auto; gap: 6px 16px; }
.leyenda span { display: flex; align-items: center; gap: 7px; white-space: nowrap; }
.leyenda .salto-ej { color: var(--tenue); border: 1px solid var(--borde); border-radius: 999px; padding: 0 6px; }
.leyenda .ayuda { grid-column: 1 / -1; color: var(--tenue); margin-top: 2px; border-top: 1px solid var(--borde); padding-top: 6px; }
@media (max-width: 700px) { .leyenda { display: none; } .navegacion select { max-width: 200px; } }

/* DIAGRAMA */
.arista { fill: none; stroke: #cdc5e0; stroke-width: 1.6; stroke-linecap: round; }
.arista.canon { stroke: var(--cabello); stroke-width: 3; }
.arista.camino { stroke: var(--dorado); stroke-width: 3; }
.forma { fill: #efeafb; stroke: var(--lila); stroke-width: 1.6; stroke-linejoin: round; filter: url(#sombra); transition: stroke-width .12s; }
.t-libro .forma { fill: var(--cabello); stroke: var(--cabello-claro); }
.t-minijuego .forma { fill: #fcecd8; stroke: var(--naranja); }
.t-revision .forma { fill: #dcf0f0; stroke: var(--aqua); }
.t-final-canonico .forma { fill: #fbefd0; stroke: var(--dorado); }
.t-final-bueno .forma { fill: #dff2e3; stroke: var(--bueno); }
.t-final-agridulce .forma { fill: #ece3f5; stroke: var(--agridulce); }
.t-final-malo .forma { fill: #f7dede; stroke: var(--malo); }
.nodo, .salto, .caja { cursor: pointer; }
.nodo:hover .forma { stroke-width: 3; }
.sel .forma, .camino .forma { stroke: var(--dorado); stroke-width: 3; }
.codigo { font: 600 11px "Segoe UI", Arial, sans-serif; fill: var(--lila-claro); text-anchor: middle; dominant-baseline: central; pointer-events: none; }
.t-libro .codigo { fill: #fff; }
.t-minijuego .codigo { fill: #a85f17; } .t-revision .codigo { fill: #2f7a7a; }
.etq { font-size: 11.5px; fill: #3a3456; text-anchor: middle; pointer-events: none;
  paint-order: stroke; stroke: var(--noche); stroke-width: 4px; stroke-linejoin: round; }
.salto rect { fill: var(--panel); stroke: var(--borde); }
.salto text { font-size: 10.5px; fill: var(--tenue); text-anchor: middle; dominant-baseline: central; }
.salto:hover rect { stroke: var(--dorado); }
.salto:hover text { fill: var(--dorado); }
.caja rect { fill: #f3c75a; stroke: #d29a22; stroke-width: 1.5; filter: url(#sombra); }
.caja text { text-anchor: middle; fill: #3a2a10; }
.caja .c1 { font-weight: 700; font-size: 15px; }
.caja .c2 { font-size: 12px; fill: #6a5020; }
.nota { font-size: 12px; fill: var(--tenue); text-anchor: middle; font-style: italic; }

/* FICHA AL HACER CLIC */
#ficha { position: absolute; z-index: 3; display: none; width: min(370px, calc(100% - 20px)); max-height: 72%; overflow: auto;
  background: var(--panel); border: 1px solid var(--borde); border-radius: 14px; padding: 14px 16px; box-shadow: 0 10px 30px rgba(60,40,110,.16); }
#ficha.abierta { display: block; animation: entrar .15s ease-out; }
@keyframes entrar { from { opacity: 0; transform: translateY(4px); } to { opacity: 1; transform: none; } }
#ficha .clave { display: inline-block; font-size: 11px; color: var(--lila-claro); background: #efeafb; border-radius: 999px; padding: 2px 9px; }
#ficha .cerrar { float: right; border: 0; background: none; font-size: 20px; line-height: 1; cursor: pointer; color: var(--tenue); }
#ficha .cerrar:hover { color: var(--dorado); }
#ficha h3 { font-size: 16px; margin: 8px 0 6px; color: #2a2545; }
#ficha p { margin: 0 0 10px; line-height: 1.5; color: var(--texto); }
#ficha h4 { font-size: 11px; text-transform: uppercase; letter-spacing: .6px; color: var(--tenue); margin: 12px 0 6px; font-weight: 600; }
#ficha ol { margin: 0; padding-left: 20px; }
#ficha li { margin-bottom: 8px; line-height: 1.4; }
#ficha li::marker { color: var(--dorado); font-weight: 600; }
#ficha .detalle { font-size: 12px; color: var(--tenue); }
#ficha a { color: var(--cabello-claro); cursor: pointer; font-size: 12px; text-decoration: none; }
#ficha a:hover { text-decoration: underline; }
#ficha::-webkit-scrollbar { width: 8px; } #ficha::-webkit-scrollbar-thumb { background: var(--borde); border-radius: 4px; }
.ficha { font-size: 12px; color: var(--tenue); }
.ficha + .ficha::before { content: "· "; }
</style>
</head>
<body>
<div id="lienzo">
  <svg id="svg" xmlns="http://www.w3.org/2000/svg"><defs><filter id="sombra" x="-30%" y="-30%" width="160%" height="170%"><feDropShadow dx="0" dy="1.5" stdDeviation="1.5" flood-color="#3c2a6e" flood-opacity=".15"/></filter></defs><g id="mundo"></g></svg>
  <div id="ficha"></div>
</div>
<div class="panel encabezado">
  <h1>Árbol de decisiones · Coraline</h1>
  <div class="resumen">{{RESUMEN}}</div>
  <div class="navegacion">
    <button id="anterior" title="Capítulo anterior (←)">◀</button>
    <select id="capitulo" aria-label="Capítulo"></select>
    <button id="siguiente" title="Capítulo siguiente (→)">▶</button>
  </div>
</div>
<div class="panel leyenda">
  <span><svg width="14" height="14"><circle cx="7" cy="7" r="6" fill="#3f74c9" stroke="#2f62b3"/></svg>escena del libro</span>
  <span><svg width="14" height="14"><circle cx="7" cy="7" r="6" fill="#efeafb" stroke="#9a88d0"/></svg>rama</span>
  <span><svg width="14" height="14"><rect x="1" y="1" width="12" height="12" rx="2" fill="#fcecd8" stroke="#d9822b"/></svg>minijuego</span>
  <span><svg width="14" height="14"><polygon points="7,1 13,7 7,13 1,7" fill="#dcf0f0" stroke="#4aa3a3"/></svg>revisión automática</span>
  <span><svg width="44" height="14"><polygon points="6,1 12,13 0,13" fill="#fbefd0" stroke="#d29a22"/><polygon points="17,1 23,13 11,13" fill="#dff2e3" stroke="#4fae6a"/><polygon points="28,1 34,13 22,13" fill="#ece3f5" stroke="#9a78c0"/><polygon points="39,1 45,13 33,13" fill="#f7dede" stroke="#c94848"/></svg>finales</span>
  <span><span class="salto-ej">↩ n03</span>regresa a esa escena</span>
  <span class="ayuda">Clic en una figura para verla · arrastra para moverte · rueda para zoom</span>
</div>
<div class="panel zoom">
  <button id="menos" title="Alejar">−</button>
  <button id="mas" title="Acercar">+</button>
  <button id="ajustar">Ajustar</button>
</div>
<script>
const D = {{DATOS}};
const NS = "http://www.w3.org/2000/svg";
const N = D.nodos;
const NOMBRE_TIPO = { "libro": "Escena del libro", "rama": "Rama", "minijuego": "Minijuego", "revision": "Revisión automática",
  "final-canonico": "Final canónico", "final-bueno": "Final bueno", "final-agridulce": "Final agridulce", "final-malo": "Final malo" };
const ANCHO_NODO = 92, ANCHO_SALTO = 64, SEPARACION = 8, ALTO_NIVEL = 105;

const svg = document.getElementById("svg");
const mundo = document.getElementById("mundo");
const ficha = document.getElementById("ficha");
const selector = document.getElementById("capitulo");
let actual = "";       // SECCION QUE SE ESTA VIENDO
let padre = {};        // ESCENA -> ESCENA DE LA QUE CUELGA EN EL DIBUJO
let pos = {};          // ESCENA -> {x, y}
let elementoDe = {};   // ESCENA -> <g> DE SU FIGURA
let aristaDe = {};     // "origen>destino" -> <path>
let limites = null;    // RECTANGULO QUE OCUPA EL CAPITULO

// DESDE DONDE SE LLEGA A CADA ESCENA
const llegadas = {};
Object.keys(N).forEach(id => { llegadas[id] = []; });
Object.keys(N).forEach(id => N[id].salidas.forEach(s => {
  if (s.destino !== id && N[s.destino] && !llegadas[s.destino].includes(id)) llegadas[s.destino].push(id);
}));

function crear(etiqueta, atributos, papa) {
  const el = document.createElementNS(NS, etiqueta);
  for (const k in atributos) el.setAttribute(k, atributos[k]);
  papa.appendChild(el);
  return el;
}
function texto(papa, clase, contenido, x, y) {
  const t = crear("text", { class: clase, x: x || 0, y: y || 0 }, papa); t.textContent = contenido; return t;
}
// PARTE UN TITULO EN DOS RENGLONES CORTOS
function partir(frase, largo) {
  const lineas = [""];
  for (const p of (frase || "").split(" ")) {
    const l = (lineas[lineas.length - 1] + " " + p).trim();
    if (l.length <= largo) lineas[lineas.length - 1] = l;
    else if (lineas.length < 2) lineas.push(p);
    else { lineas[1] = lineas[1].slice(0, largo - 1) + "…"; break; }
  }
  return lineas.map(l => l.length > largo ? l.slice(0, largo - 1) + "…" : l);
}
// UNA OPCION ES DEL LIBRO SOLO SI SALE DE UNA ESCENA DEL LIBRO (LAS RAMAS COPIAN "canonica" AL REGRESAR)
function delLibro(origen, s) { return s.canonica && N[origen].tipo !== "rama"; }
function nombreSeccion(id) { const s = D.secciones.find(s => s.id === id); return s.id === "fin" ? "Desenlace" : s.nombre; }

// 1) QUIEN CUELGA DE QUIEN: PRIMERO LA RUTA DEL LIBRO, LUEGO LO DEMAS POR NIVELES
function armarArbol(seccion) {
  const dentro = new Set(Object.keys(N).filter(id => N[id].seccion === seccion.id));
  const raices = [seccion.raiz], orden = [seccion.raiz];
  padre[seccion.raiz] = null;
  let id = seccion.raiz;
  while (true) {
    const s = N[id].salidas.find(s => s.canonica && s.destino !== id);
    if (!s || !dentro.has(s.destino) || s.destino in padre) break;
    padre[s.destino] = id; orden.push(s.destino); id = s.destino;
  }
  let i = 0;
  while (true) {
    for (; i < orden.length; i++) {
      for (const s of N[orden[i]].salidas) {
        if (dentro.has(s.destino) && !(s.destino in padre)) { padre[s.destino] = orden[i]; orden.push(s.destino); }
      }
    }
    // ESCENAS QUE SOLO SE ALCANZAN DESDE OTRA SECCION: EMPIEZAN SU PROPIO ARBOL
    const suelta = [...dentro].find(x => !(x in padre));
    if (!suelta) break;
    padre[suelta] = null; raices.push(suelta); orden.push(suelta);
  }
  return raices.map(r => rama(r, 0));
}

function rama(id, nivel) {
  const item = { id: id, nivel: nivel, hijos: [] };
  const vistos = new Set();
  for (const s of N[id].salidas) {
    if (s.destino === id || vistos.has(s.destino)) continue;
    vistos.add(s.destino);
    if (padre[s.destino] === id) item.hijos.push(Object.assign(rama(s.destino, nivel + 1), { salida: s }));
    else item.hijos.push({ salto: true, destino: s.destino, nivel: nivel + 1, hijos: [], salida: s });
  }
  // LA OPCION DEL LIBRO VA AL CENTRO PARA QUE LA RUTA PRINCIPAL BAJE DERECHA
  const c = item.hijos.findIndex(h => h.salida.canonica && !h.salto);
  if (c >= 0 && item.hijos.length > 2) {
    const h = item.hijos.splice(c, 1)[0];
    item.hijos.splice(Math.floor(item.hijos.length / 2), 0, h);
  }
  return item;
}

// 2) DONDE VA CADA FIGURA: CADA PAPA QUEDA CENTRADO SOBRE SUS HIJOS
function medir(item) {
  let suma = 0;
  item.hijos.forEach((h, i) => { suma += medir(h) + (i ? SEPARACION : 0); });
  item.anchoHijos = suma;
  // UN SALTO OCUPA LO QUE MIDE SU PILDORA, PARA QUE NO SE ENCIME CON LA DE AL LADO
  const propio = item.salto ? Math.max(ANCHO_SALTO, textoDelSalto(item.destino).length * 6 + 22) : ANCHO_NODO;
  item.ancho = Math.max(propio, suma);
  return item.ancho;
}
function colocar(item, izquierda, arriba) {
  item.y = arriba + item.nivel * ALTO_NIVEL;
  if (!item.hijos.length) { item.x = izquierda + item.ancho / 2; return; }
  let x = izquierda + (item.ancho - item.anchoHijos) / 2;
  item.hijos.forEach(h => { colocar(h, x, arriba); x += h.ancho + SEPARACION; });
  item.x = (item.hijos[0].x + item.hijos[item.hijos.length - 1].x) / 2;
}
function profundidad(item) { return Math.max(item.nivel, ...item.hijos.map(profundidad)); }

// 3) DIBUJO
function forma(g, tipo) {
  if (tipo.startsWith("final")) return crear("polygon", { class: "forma", points: "0,-24 24,20 -24,20" }, g);
  if (tipo === "revision") return crear("polygon", { class: "forma", points: "0,-22 22,0 0,22 -22,0" }, g);
  if (tipo === "minijuego") return crear("rect", { class: "forma", x: -19, y: -19, width: 38, height: 38, rx: 4 }, g);
  return crear("circle", { class: "forma", r: 21 }, g);
}
// LINEA DE PAPA A HIJO CON LAS ESQUINAS REDONDEADAS
function codo(x1, y1, x2, y2) {
  const medio = y1 + (ALTO_NIVEL - 44) / 2, r = Math.min(8, Math.abs(x2 - x1) / 2);
  if (r < 1) return `M${x1},${y1} V${y2}`;
  const lado = x2 > x1 ? 1 : -1;
  return `M${x1},${y1} V${medio - r} Q${x1},${medio} ${x1 + lado * r},${medio} H${x2 - lado * r} Q${x2},${medio} ${x2},${medio + r} V${y2}`;
}
function textoDelSalto(destino) {
  const d = N[destino];
  if (!d) return "→ " + destino;
  if (d.tipo.startsWith("final")) return "fin: " + partir(d.titulo, 12)[0];
  if (d.seccion === actual) return "↩ " + d.codigo;
  if (D.secciones.some(s => s.raiz === destino)) return "→ " + nombreSeccion(d.seccion).replace("Capítulo", "Cap.");
  return "→ " + destino;
}

function dibujar(item, papaItem, capaLineas, capaFiguras) {
  if (papaItem) {
    const a = crear("path", { class: "arista" + (delLibro(papaItem.id, item.salida) ? " canon" : ""),
      d: codo(papaItem.x, papaItem.y + 22, item.x, item.y - (item.salto ? 11 : 22)) }, capaLineas);
    crear("title", {}, a).textContent = item.salida.texto;
    if (!item.salto) aristaDe[papaItem.id + ">" + item.id] = a;
  }
  if (item.salto) {
    const g = crear("g", { class: "salto", transform: `translate(${item.x},${item.y})` }, capaFiguras);
    g.dataset.destino = item.destino;
    const etiqueta = textoDelSalto(item.destino);
    const w = etiqueta.length * 6 + 14;
    crear("rect", { x: -w / 2, y: -10, width: w, height: 20, rx: 10 }, g);
    texto(g, "", etiqueta, 0, 0);
    crear("title", {}, g).textContent = "Ir a " + item.destino + (N[item.destino] && N[item.destino].titulo ? " · " + N[item.destino].titulo : "");
    return;
  }
  const n = N[item.id];
  pos[item.id] = { x: item.x, y: item.y };
  const g = crear("g", { class: "nodo t-" + n.tipo, transform: `translate(${item.x},${item.y})` }, capaFiguras);
  g.dataset.id = item.id;
  forma(g, n.tipo);
  if (n.codigo) texto(g, "codigo", n.codigo, 0, n.tipo.startsWith("final") ? 6 : 0);
  partir(n.titulo || (n.tipo === "revision" ? "revisión" : ""), 14).forEach((l, i) => texto(g, "etq", l, 0, 36 + i * 13));
  elementoDe[item.id] = g;
  item.hijos.forEach(h => dibujar(h, item, capaLineas, capaFiguras));
}

function dibujarSeccion(id) {
  actual = id; selector.value = id;
  padre = {}; pos = {}; elementoDe = {}; aristaDe = {};
  mundo.innerHTML = "";
  cerrarFicha();
  const s = D.secciones.find(s => s.id === id);
  const arboles = armarArbol(s);
  let ancho = 0;
  arboles.forEach((a, i) => { ancho += medir(a) + (i ? 40 : 0); });
  const capaLineas = crear("g", {}, mundo), capaFiguras = crear("g", {}, mundo);
  const inicio = 110;
  let x = -ancho / 2, fondo = inicio;
  arboles.forEach(a => {
    colocar(a, x, inicio); x += a.ancho + 40;
    dibujar(a, null, capaLineas, capaFiguras);
    fondo = Math.max(fondo, inicio + profundidad(a) * ALTO_NIVEL + 50);
  });
  if (arboles.length > 1) {
    const sueltos = arboles.slice(1);
    texto(capaFiguras, "nota", "se llega directo desde una rama", (sueltos[0].x + sueltos[sueltos.length - 1].x) / 2, inicio - 45);
  }
  // CAJA DEL CAPITULO, COMO LA "PREGUNTA" DEL DIAGRAMA
  const raiz = pos[s.raiz];
  const caja = crear("g", { class: "caja", transform: `translate(${raiz.x},30)` }, capaFiguras);
  caja.dataset.id = s.raiz;
  crear("rect", { x: -125, y: -26, width: 250, height: 54, rx: 10 }, caja);
  texto(caja, "c1", s.nombre, 0, -4);
  texto(caja, "c2", s.titulo, 0, 15);
  crear("path", { class: "arista canon", d: `M${raiz.x},56 V${raiz.y - 22}` }, capaLineas);
  limites = { minX: Math.min(-ancho / 2, raiz.x - 130), maxX: Math.max(ancho / 2, raiz.x + 130), minY: 0, maxY: fondo };
  ajustar();
}

// 4) CAMARA: ARRASTRAR Y RUEDA
const cam = { x: 0, y: 0, k: 1 };
function aplicar() { mundo.setAttribute("transform", `translate(${cam.x},${cam.y}) scale(${cam.k})`); }
function ajustar() {
  const r = svg.getBoundingClientRect(), w = limites.maxX - limites.minX + 60, h = limites.maxY - limites.minY + 40;
  cam.k = Math.max(.45, Math.min(1, r.width / w, r.height / h));
  cam.x = r.width / 2 - (limites.minX + limites.maxX) / 2 * cam.k;
  cam.y = 20;
  aplicar();
}
function zoom(px, py, factor) {
  const k = Math.max(.15, Math.min(2.5, cam.k * factor));
  cam.x = px - (px - cam.x) * (k / cam.k); cam.y = py - (py - cam.y) * (k / cam.k); cam.k = k; aplicar();
  cerrarFicha();
}
function centrar(id) {
  const r = svg.getBoundingClientRect(), p = pos[id];
  cam.k = Math.max(cam.k, .8);
  cam.x = r.width / 2 - p.x * cam.k - (r.width > 800 ? 180 : 0);
  cam.y = r.height / 3 - p.y * cam.k;
  aplicar();
}
svg.addEventListener("wheel", ev => {
  ev.preventDefault();
  const r = svg.getBoundingClientRect();
  zoom(ev.clientX - r.left, ev.clientY - r.top, Math.exp(-ev.deltaY * .0015));
}, { passive: false });
let arrastre = null, seArrastro = false;
svg.addEventListener("pointerdown", ev => { arrastre = { x: ev.clientX, y: ev.clientY, cx: cam.x, cy: cam.y }; seArrastro = false; });
window.addEventListener("pointermove", ev => {
  if (!arrastre) return;
  const dx = ev.clientX - arrastre.x, dy = ev.clientY - arrastre.y;
  if (!seArrastro && Math.hypot(dx, dy) < 5) return;
  if (!seArrastro) cerrarFicha();
  seArrastro = true;
  cam.x = arrastre.cx + dx; cam.y = arrastre.cy + dy; aplicar();
});
window.addEventListener("pointerup", () => { arrastre = null; });

// 5) FICHA AL HACER CLIC
function limpiarSeleccion() { document.querySelectorAll(".sel, .camino").forEach(el => el.classList.remove("sel", "camino")); }
function seleccionar(id) {
  limpiarSeleccion();
  elementoDe[id].classList.add("sel");
  // EL CAMINO DESDE EL INICIO DEL CAPITULO HASTA ESTA ESCENA
  for (let h = id; padre[h]; h = padre[h]) {
    aristaDe[padre[h] + ">" + h].classList.add("camino");
    elementoDe[padre[h]].classList.add("camino");
  }
}
function agregar(papa, etiqueta, clase, contenido) {
  const el = document.createElement(etiqueta); if (clase) el.className = clase;
  if (contenido !== undefined) el.textContent = contenido;
  papa.appendChild(el); return el;
}
function enlace(papa, id, contenido) {
  const a = agregar(papa, "a", "", contenido); a.onclick = () => irA(id); return a;
}
function abrirFicha(id) {
  const n = N[id];
  ficha.innerHTML = "";
  agregar(ficha, "button", "cerrar", "×").onclick = cerrarFicha;
  agregar(ficha, "span", "clave", (NOMBRE_TIPO[n.tipo] || n.tipo) + " · " + id);
  agregar(ficha, "h3", "", n.titulo || id);
  agregar(ficha, "p", "", n.texto);
  if (n.salidas.length) {
    agregar(ficha, "h4", "", n.tipo === "revision" ? "Revisa:" : "Opciones:");
    const ol = agregar(ficha, "ol");
    n.salidas.forEach(s => {
      const li = agregar(ol, "li");
      agregar(li, "div", "", s.texto + (delLibro(id, s) ? " (libro)" : ""));
      if (s.fichas) agregar(li, "div", "detalle").innerHTML = s.fichas.replace(/<span class="ficha libro">del libro<\\/span>/, "");
      if (s.puente) agregar(li, "div", "detalle", "Empieza con: «" + s.puente + "»");
      if (s.destino !== id) enlace(li, s.destino, "ir a " + s.destino + (N[s.destino] && N[s.destino].titulo ? " (" + N[s.destino].titulo + ")" : ""));
    });
  }
  if (llegadas[id].length) {
    agregar(ficha, "h4", "", "Se llega desde:");
    const div = agregar(ficha, "div");
    llegadas[id].forEach((o, i) => { if (i) div.appendChild(document.createTextNode(", ")); enlace(div, o, o); });
  }
  ficha.classList.add("abierta");
  ficha.scrollTop = 0;
  // A UN LADO DE LA FIGURA, SIN SALIRSE DEL LIENZO
  const r = svg.getBoundingClientRect(), p = pos[id];
  const sx = cam.x + p.x * cam.k, sy = cam.y + p.y * cam.k;
  let x = sx + 30 * cam.k + 15;
  if (x + ficha.offsetWidth > r.width - 10) x = sx - 30 * cam.k - 15 - ficha.offsetWidth;
  ficha.style.left = Math.max(10, x) + "px";
  ficha.style.top = Math.max(10, Math.min(r.height - ficha.offsetHeight - 10, sy - 40)) + "px";
}
function cerrarFicha() { ficha.classList.remove("abierta"); limpiarSeleccion(); }
function irA(id) {
  if (!N[id]) return;
  if (N[id].seccion !== actual) dibujarSeccion(N[id].seccion);
  centrar(id); seleccionar(id); abrirFicha(id);
}
svg.addEventListener("click", ev => {
  if (seArrastro) return;
  const g = ev.target.closest(".nodo, .salto, .caja");
  if (!g) { cerrarFicha(); return; }
  if (g.classList.contains("salto")) { irA(g.dataset.destino); return; }
  seleccionar(g.dataset.id); abrirFicha(g.dataset.id);
});

// 6) CONTROLES
D.secciones.forEach(s => { const o = agregar(selector, "option", "", s.nombre + ": " + s.titulo); o.value = s.id; });
function cambiar(paso) {
  const i = D.secciones.findIndex(s => s.id === actual) + paso;
  if (i >= 0 && i < D.secciones.length) dibujarSeccion(D.secciones[i].id);
}
selector.onchange = () => dibujarSeccion(selector.value);
document.getElementById("anterior").onclick = () => cambiar(-1);
document.getElementById("siguiente").onclick = () => cambiar(1);
document.getElementById("mas").onclick = () => { const r = svg.getBoundingClientRect(); zoom(r.width / 2, r.height / 2, 1.25); };
document.getElementById("menos").onclick = () => { const r = svg.getBoundingClientRect(); zoom(r.width / 2, r.height / 2, 1 / 1.25); };
document.getElementById("ajustar").onclick = () => { cerrarFicha(); ajustar(); };
document.addEventListener("keydown", ev => {
  if (ev.target.tagName === "SELECT") return;
  if (ev.key === "Escape") cerrarFicha();
  if (ev.key === "ArrowLeft") cambiar(-1);
  if (ev.key === "ArrowRight") cambiar(1);
});

dibujarSeccion("cap01");
</script>
</body>
</html>
"""


if __name__ == "__main__":
    main()
