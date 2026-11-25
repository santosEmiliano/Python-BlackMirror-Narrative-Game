"""Textos que arma el motor con lo que hizo el jugador: bloques de la sala final e informes."""

from collections import defaultdict

CAPITULOS_JUGABLES = ("rescate", "llamada", "numero")
SILENCIO = "…"


def _hora(hora):
    return hora or "--:--"


def _sin_museo(partida):
    return [decision for decision in partida.decisiones if decision.capitulo in CAPITULOS_JUGABLES]


def _con_orden(partida):
    return [decision for decision in partida.decisiones if decision.orden]


# --------------------------------------------------------------------------- bloques de @mostrar

def bloque_registro(partida):
    """Las órdenes enviadas, agrupadas por sujeto, con su hora."""
    por_sujeto = defaultdict(list)
    for decision in _sin_museo(partida):
        if decision.orden:
            por_sujeto[decision.sujeto].append(decision)
    lineas = []
    for sujeto, decisiones in por_sujeto.items():
        lineas.append(sujeto.upper())
        lineas += [f"  {_hora(d.hora)}  {d.orden}" for d in decisiones]
    return lineas or ["(Ningún mensaje programado.)"]


def porcentaje_guion(partida):
    """Porcentaje de decisiones vigentes que coincidieron con la línea original."""
    vigentes = [decision for decision in _sin_museo(partida) if not decision.revertida]
    if not vigentes:
        return 0
    return round(100 * sum(decision.canon for decision in vigentes) / len(vigentes))


def bloque_guion(partida):
    return [f"COINCIDENCIA CON EL GUION: {porcentaje_guion(partida)} %"]


def bloque_perdidos(partida):
    lineas = [f"SUJETOS PERDIDOS BAJO SU TURNO: {len(partida.perdidos)}"]
    return lineas + [f"  · {costo}" for costo in partida.perdidos]


def bloque_camara(partida):
    """Las tres decisiones más rápidas y la más lenta, con sus segundos."""
    decisiones = sorted(_con_orden(partida), key=lambda decision: decision.segundos)
    if not decisiones:
        return ["SIN REGISTRO DE CÁMARA."]
    lineas = ["TUS DECISIONES MÁS RÁPIDAS:"]
    lineas += [f"  {d.segundos:5.1f} s  {d.orden}" for d in decisiones[:3]]
    lineas += ["LA QUE MÁS TARDASTE:", f"  {decisiones[-1].segundos:5.1f} s  {decisiones[-1].orden}"]
    return lineas


def _orden_de_noticia(fin):
    """Los titulares empiezan con la hora de la noticia («16:00 — …»). Los que no la tienen van al final."""
    hora, separador, _ = fin.titular.partition(" — ")
    return (not separador, hora)


def bloque_noticias(partida):
    """Los titulares de los finales de capítulo, ordenados por la hora de cada noticia."""
    con_titular = sorted((fin for fin in partida.fines if fin.titular), key=_orden_de_noticia)
    return [f"  {fin.titular}" for fin in con_titular]


BLOQUES = {
    "registro": bloque_registro,
    "guion": bloque_guion,
    "perdidos": bloque_perdidos,
    "camara": bloque_camara,
    "noticias": bloque_noticias,
}


# --------------------------------------------------------------------------- informe de capítulo

def _linea_consecuencia(decision):
    nota = " (antes de reintentar)" if decision.revertida else ""
    return f"  · {decision.consecuencia}{nota}"


def informe_capitulo(historia, partida, capitulo, titulo, progreso):
    """Pantalla principal del informe: lo que importó, lo que costó y lo que falta por descubrir."""
    meta = historia.capitulos[capitulo]["meta"]
    decisiones = partida.decisiones_de(capitulo)
    lineas = [f"INFORME DEL SUJETO: {meta['sujeto']}", f"RESULTADO: {titulo}", ""]

    for encabezado, peso in (("DECISIONES QUE CAMBIARON TODO", "grande"), ("LO QUE TAMBIÉN TUVO UN PRECIO", "mediana")):
        grupo = [decision for decision in decisiones if decision.peso == peso]
        if grupo:
            lineas.append(encabezado)
            lineas += [_linea_consecuencia(decision) for decision in grupo]
            lineas.append("")

    finales = historia.finales_de(capitulo)
    sin_descubrir = [final for final in finales if final not in progreso.finales]
    lineas.append(f"CAMINOS NO TOMADOS: {len(sin_descubrir)} de {len(finales)}")
    if sin_descubrir:
        lineas.append("  " + " ".join("???" for _ in sin_descubrir))

    nodos = historia.capitulos[capitulo]["nodos"]
    vistos = sum(nodo["id"] in progreso.nodos for nodo in nodos)
    lineas.append(f"HISTORIA DESCUBIERTA: {round(100 * vistos / len(nodos))} %")
    lineas.append(f"CONFIANZA DE LOS SUJETOS: ★ {partida.karma:.2f} de 5")
    return lineas


def informe_completo(partida, capitulo):
    """Pantalla de «ver todas»: cada decisión del capítulo, con su orden y su consecuencia."""
    lineas = ["TODAS TUS DECISIONES"]
    for decision in partida.decisiones_de(capitulo):
        orden = SILENCIO if decision.por_tiempo else decision.orden or SILENCIO
        lineas.append(f"  {_hora(decision.hora)}  «{orden}»")
        if decision.consecuencia:
            lineas.append("  " + _linea_consecuencia(decision))
    return lineas


def recorrido(historia, partida):
    """El mapa de ramificaciones del jugador: lo que eligió en cada nodo, capítulo por capítulo."""
    lineas = ["TU RECORRIDO"]
    for capitulo in ("museo", *CAPITULOS_JUGABLES):
        decisiones = partida.decisiones_de(capitulo)
        if decisiones:
            lineas += ["", historia.capitulos[capitulo]["titulo"].upper()]
            lineas += [f"  {d.nodo:6} {d.texto}" + (" (revertida)" if d.revertida else "") for d in decisiones]
    return lineas
