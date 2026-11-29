"""Lee los archivos de historia/, valida el árbol de decisiones y genera el visor HTML.

Uso:
    python3 herramientas/arbol.py

Salidas:
    historia/historia.json        el árbol completo, listo para que lo lea el juego
    arbol_de_decisiones.html      visor del árbol para abrir en el navegador

El formato de los archivos .md está descrito en docs/propuesta_historia.md (apéndice A).
"""

import json
import re
import sys
from collections import deque
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
CARPETA_HISTORIA = RAIZ / "historia"
CARPETA_VENDOR = Path(__file__).resolve().parent / "vendor"
SALIDA_JSON = CARPETA_HISTORIA / "historia.json"
SALIDA_HTML = RAIZ / "arbol_de_decisiones.html"

KARMA_INICIAL = 2.5
NODO_REGRESO_MUSEO = "M020"
NODO_INICIO_JUEGO = "M000"


# --------------------------------------------------------------------------- lectura

def leer_condicion(texto):
    """'jane_sabe&!dedo&k>=3.5' -> lista de términos. Lista vacía = siempre verdadera."""
    if not texto:
        return []
    return [termino.strip() for termino in texto.split("&") if termino.strip()]


def leer_opcion(linea, origen):
    campos = [campo.strip() for campo in linea[1:].split(" | ")]
    if "->" not in campos[0]:
        raise ValueError(f"{origen}: opción sin destino «->»: {linea}")
    texto, destino = campos[0].rsplit("->", 1)
    opcion = {
        "texto": texto.strip(),
        "destino": destino.strip(),
        "karma": 0.0,
        "orden": None,
        "canon": False,
        "silencio": False,
        "reintento": False,
        "condicion": [],
        "marcas": [],
        "peso": None,
        "consecuencia": None,
    }
    if len(campos) > 1 and campos[1]:
        opcion["karma"] = float(campos[1])
    if len(campos) > 2 and campos[2] not in ("", "—"):
        opcion["orden"] = campos[2]
    for campo in campos[3:]:
        if campo[:3] in ("=g ", "=m ", "=p "):
            opcion["peso"] = {"g": "grande", "m": "mediana", "p": "pequeña"}[campo[1]]
            opcion["consecuencia"] = campo[3:].strip()
            continue
        for etiqueta in campo.split():
            if etiqueta == "canon":
                opcion["canon"] = True
            elif etiqueta == "silencio":
                opcion["silencio"] = True
            elif etiqueta == "reintento":
                opcion["reintento"] = True
            elif etiqueta.startswith("si:"):
                opcion["condicion"] = leer_condicion(etiqueta[3:])
            elif etiqueta.startswith("+"):
                opcion["marcas"].append(etiqueta[1:])
            else:
                raise ValueError(f"{origen}: etiqueta desconocida «{etiqueta}» en: {linea}")
    return opcion


def nodo_vacio(identificador, hora, lugar, capitulo):
    return {
        "id": identificador,
        "capitulo": capitulo,
        "hora": hora,
        "lugar": lugar,
        "texto": [],
        "tiempo": None,
        "marcas": [],
        "ir": [],
        "fallo": None,
        "costo": None,
        "liberacion": False,
        "fin": None,
        "titular": None,
        "final": None,
        "mostrar": None,
        "entrada": None,
        "opciones": [],
    }


def leer_archivo(ruta):
    lineas = ruta.read_text(encoding="utf-8").splitlines()
    capitulo = {"titulo": None, "meta": {}, "nodos": {}, "orden": []}
    nodo = None
    en_comentario = False

    for numero, linea_cruda in enumerate(lineas, start=1):
        origen = f"{ruta.name}:{numero}"
        linea = linea_cruda.rstrip()

        if en_comentario:
            if "-->" in linea:
                en_comentario = False
            continue
        if linea.lstrip().startswith("<!--"):
            if "-->" not in linea:
                en_comentario = True
            continue

        if linea.startswith("# ") and capitulo["titulo"] is None:
            capitulo["titulo"] = linea[2:].strip()
            continue

        if linea.startswith("## "):
            partes = [parte.strip() for parte in linea[3:].split("|")]
            partes += [""] * (3 - len(partes))
            identificador, hora, lugar = partes[0], partes[1] or None, partes[2] or None
            if identificador in capitulo["nodos"]:
                raise ValueError(f"{origen}: nodo repetido {identificador}")
            nodo = nodo_vacio(identificador, hora, lugar, capitulo["meta"].get("capitulo"))
            capitulo["nodos"][identificador] = nodo
            capitulo["orden"].append(identificador)
            continue

        if linea.startswith("@"):
            clave, _, valor = linea[1:].partition(" ")
            valor = valor.strip()
            if nodo is None:
                capitulo["meta"][clave] = valor
                continue
            if clave == "tiempo":
                nodo["tiempo"] = int(valor)
            elif clave == "marca":
                nodo["marcas"] += valor.split()
            elif clave == "ir":
                destino, _, resto = valor.partition(" ")
                condicion = resto.strip()[3:] if resto.strip().startswith("si:") else ""
                nodo["ir"].append({"destino": destino, "condicion": leer_condicion(condicion)})
            elif clave == "fallo":
                nodo["fallo"] = valor
            elif clave == "costo":
                nodo["costo"] = valor
            elif clave == "liberacion":
                nodo["liberacion"] = True
            elif clave == "fin":
                nodo["fin"] = valor
            elif clave == "final":
                nodo["final"] = valor
            elif clave == "titular":
                nodo["titular"] = valor
            elif clave == "mostrar":
                nodo["mostrar"] = valor
            elif clave == "entrada":
                nodo["entrada"] = valor
            else:
                raise ValueError(f"{origen}: atributo desconocido @{clave}")
            continue

        if linea.startswith(">"):
            if nodo is None:
                raise ValueError(f"{origen}: opción fuera de un nodo")
            nodo["opciones"].append(leer_opcion(linea, origen))
            continue

        if linea.strip() and nodo is not None:
            coincidencia = re.match(r"^\[si:([^\]]+)\]\s*(.*)$", linea.strip())
            if coincidencia:
                nodo["texto"].append({"si": leer_condicion(coincidencia.group(1)), "texto": coincidencia.group(2)})
            else:
                nodo["texto"].append({"si": [], "texto": linea.strip()})

    return capitulo


# --------------------------------------------------------------------------- validación

def cumple(condicion, marcas, karma):
    """Igual que juego.historia.cumple, copiada para que esta herramienta no dependa del juego."""
    for termino in condicion:
        coincidencia = re.match(r"^k(>=|<=|>|<)([0-9.]+)$", termino)
        if coincidencia:
            operador, valor = coincidencia.group(1), float(coincidencia.group(2))
            if operador == ">=" and not karma >= valor:
                return False
            if operador == "<=" and not karma <= valor:
                return False
            if operador == ">" and not karma > valor:
                return False
            if operador == "<" and not karma < valor:
                return False
        elif termino.startswith("!"):
            if termino[1:] in marcas:
                return False
        elif termino not in marcas:
            return False
    return True


def destinos_de(nodo):
    destinos = [opcion["destino"] for opcion in nodo["opciones"]]
    destinos += [salto["destino"] for salto in nodo["ir"]]
    if nodo["fallo"] and not nodo["opciones"]:
        destinos.append(nodo["fallo"])
    if nodo["fin"] and not nodo["final"]:
        destinos.append(NODO_REGRESO_MUSEO)
    return destinos


def recorrer_linea_original(capitulo, todos):
    """Simula una partida eligiendo siempre la opción marcada como canon."""
    actual = capitulo["meta"]["inicio"]
    marcas, karma, camino = set(), KARMA_INICIAL, []
    for _ in range(300):
        nodo = todos[actual]
        camino.append(actual)
        marcas.update(nodo["marcas"])
        if nodo["fin"]:
            return camino, nodo["fin"], None
        if nodo["fallo"]:
            return camino, None, f"la línea original cae en un fallo ({actual})"
        if nodo["ir"]:
            siguiente = next((s["destino"] for s in nodo["ir"] if cumple(s["condicion"], marcas, karma)), None)
            if siguiente is None:
                return camino, None, f"ningún @ir se cumple en {actual}"
            actual = siguiente
            continue
        canonicas = [o for o in nodo["opciones"] if o["canon"] and cumple(o["condicion"], marcas, karma)]
        if len(canonicas) != 1:
            return camino, None, f"{actual} tiene {len(canonicas)} opciones canon disponibles"
        elegida = canonicas[0]
        marcas.update(elegida["marcas"])
        karma = max(0.0, min(5.0, karma + elegida["karma"]))
        actual = elegida["destino"]
    return camino, None, "la línea original no termina"


def validar(capitulos):
    """Revisa que el árbol no tenga destinos rotos, nodos sin salida ni nodos imposibles de alcanzar."""
    todos = {}
    for capitulo in capitulos:
        todos.update(capitulo["nodos"])

    errores, avisos = [], []

    for identificador, nodo in todos.items():
        for destino in destinos_de(nodo):
            if destino not in todos:
                errores.append(f"{identificador}: destino inexistente {destino}")
        sin_salida = not (nodo["opciones"] or nodo["ir"] or nodo["fallo"] or nodo["fin"])
        if sin_salida:
            errores.append(f"{identificador}: nodo sin salida (sin opciones, @ir, @fallo ni @fin)")
        if nodo["tiempo"] and not any(o["silencio"] for o in nodo["opciones"]):
            avisos.append(f"{identificador}: tiene temporizador pero ninguna opción marcada como silencio")
        if nodo["opciones"] and nodo["ir"]:
            errores.append(f"{identificador}: tiene opciones y @ir a la vez")
        if nodo["fin"] and not nodo["final"] and not nodo["titular"]:
            avisos.append(f"{identificador}: final de capítulo sin @titular")
        if nodo["fallo"] and nodo["opciones"] and not any(o["reintento"] and o["destino"] == nodo["fallo"] for o in nodo["opciones"]):
            errores.append(f"{identificador}: fallo con opciones pero sin una opción «reintento» hacia {nodo['fallo']}")
        if nodo["opciones"] and all(o["condicion"] for o in nodo["opciones"]):
            avisos.append(f"{identificador}: todas sus opciones son condicionales")
        if nodo["capitulo"] != "museo":
            for opcion in nodo["opciones"]:
                if not opcion["consecuencia"]:
                    avisos.append(f"{identificador}: opción sin consecuencia para el informe: {opcion['texto']}")

    # Recorrido en anchura desde el inicio: lo que no se alcance es un nodo huérfano.
    alcanzados, cola = {NODO_INICIO_JUEGO}, deque([NODO_INICIO_JUEGO])
    while cola:
        actual = cola.popleft()
        for destino in destinos_de(todos[actual]):
            if destino in todos and destino not in alcanzados:
                alcanzados.add(destino)
                cola.append(destino)
    for identificador in todos:
        if identificador not in alcanzados:
            errores.append(f"{identificador}: inalcanzable desde {NODO_INICIO_JUEGO}")

    for capitulo in capitulos:
        if capitulo["meta"]["capitulo"] == "museo":
            continue
        camino, final, problema = recorrer_linea_original(capitulo, todos)
        capitulo["linea_original"] = camino
        capitulo["final_original"] = final
        if problema:
            errores.append(f"[{capitulo['titulo']}] {problema}")

    return errores, avisos


def estadisticas(capitulos):
    filas = []
    for capitulo in capitulos:
        nodos = capitulo["nodos"].values()
        filas.append({
            "capitulo": capitulo["titulo"],
            "decisiones": sum(1 for n in nodos if n["opciones"]),
            "opciones": sum(len(n["opciones"]) for n in nodos),
            "finales": sum(1 for n in nodos if n["fin"]),
            "fallos": sum(1 for n in nodos if n["fallo"]),
            "nodos": len(capitulo["nodos"]),
            "consecuencias": sum(1 for n in nodos for o in n["opciones"] if o["consecuencia"]),
        })
    return filas


# --------------------------------------------------------------------------- visor HTML

def libreria(nombre, url):
    ruta = CARPETA_VENDOR / nombre
    if ruta.exists():
        return f"<script>{ruta.read_text(encoding='utf-8')}</script>"
    return f'<script src="{url}"></script>'


def generar_html(datos):
    plantilla = (Path(__file__).resolve().parent / "plantilla_arbol.html").read_text(encoding="utf-8")
    librerias = "\n".join([
        libreria("cytoscape.min.js", "https://cdnjs.cloudflare.com/ajax/libs/cytoscape/3.30.2/cytoscape.min.js"),
        libreria("dagre.min.js", "https://cdnjs.cloudflare.com/ajax/libs/dagre/0.8.5/dagre.min.js"),
        libreria("cytoscape-dagre.js", "https://unpkg.com/cytoscape-dagre@2.5.0/cytoscape-dagre.js"),
    ])
    json_seguro = json.dumps(datos, ensure_ascii=False).replace("</", "<\\/")
    return plantilla.replace("/*LIBRERIAS*/", librerias).replace("/*DATOS*/", json_seguro)


# --------------------------------------------------------------------------- principal

def main():
    archivos = sorted(CARPETA_HISTORIA.glob("[0-9][0-9]_*.md"))
    capitulos = [leer_archivo(ruta) for ruta in archivos]
    errores, avisos = validar(capitulos)
    filas = estadisticas(capitulos)

    print(f"{'Capítulo':<22}{'Decisiones':>11}{'Opciones':>10}{'Finales':>9}{'Fallos':>8}{'Nodos':>7}{'Informe':>9}")
    for fila in filas:
        print(f"{fila['capitulo']:<22}{fila['decisiones']:>11}{fila['opciones']:>10}{fila['finales']:>9}{fila['fallos']:>8}{fila['nodos']:>7}{fila['consecuencias']:>9}")
    print(f"{'TOTAL':<22}{sum(f['decisiones'] for f in filas):>11}{sum(f['opciones'] for f in filas):>10}"
          f"{sum(f['finales'] for f in filas):>9}{sum(f['fallos'] for f in filas):>8}{sum(f['nodos'] for f in filas):>7}{sum(f['consecuencias'] for f in filas):>9}")

    for capitulo in capitulos:
        if capitulo.get("final_original"):
            print(f"Línea original de «{capitulo['titulo']}»: {len(capitulo['linea_original'])} nodos -> final «{capitulo['final_original']}»")

    for aviso in avisos:
        print(f"AVISO  {aviso}")
    for error in errores:
        print(f"ERROR  {error}")

    datos = {
        "karma_inicial": KARMA_INICIAL,
        "inicio": NODO_INICIO_JUEGO,
        "regreso_museo": NODO_REGRESO_MUSEO,
        "estadisticas": filas,
        "capitulos": [
            {
                "id": c["meta"]["capitulo"],
                "titulo": c["titulo"],
                "meta": c["meta"],
                "linea_original": c.get("linea_original", []),
                "nodos": [c["nodos"][i] for i in c["orden"]],
            }
            for c in capitulos
        ],
    }
    SALIDA_JSON.write_text(json.dumps(datos, ensure_ascii=False, indent=1), encoding="utf-8")
    SALIDA_HTML.write_text(generar_html(datos), encoding="utf-8")
    print(f"\nGenerados: {SALIDA_JSON.relative_to(RAIZ)} y {SALIDA_HTML.relative_to(RAIZ)}")
    return 1 if errores else 0


if __name__ == "__main__":
    sys.exit(main())
