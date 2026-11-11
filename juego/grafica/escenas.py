"""Qué ilustración y qué cinemática le toca a cada nodo de la historia.

Los fondos estan en assets/fondos/<id>.jpg. Si falta alguno, la ventana usa su respaldo
o un fondo provisional, así que el juego funciona aunque no estén todas las ilustraciones.
"""

FONDO_POR_LUGAR = {
    # Museo
    "Una calle sin tráfico": "museo_calle",
    "Puerta del museo": "museo_calle",
    "Taquilla": "museo_taquilla",
    "Vestíbulo": "museo_vestibulo",
    "Cuarta puerta": "museo_cuarta_puerta",
    "Sala de conmutación": "museo_conmutacion",
    "La calle": "museo_cocina_noche",
    "Vestíbulo del Black Museum": "museo_curador",
    # El rescate
    "Vestíbulo, frente a la primera puerta": "museo_vestibulo",
    "Dormitorio, Downing Street": "r_dormitorio",
    "Sala COBR": "r_cobr",
    "Pasillo de Downing Street": "r_pasillo",
    "Cocina del departamento privado": "r_departamento",
    "Departamento privado": "r_departamento",
    "Despacho del primer ministro": "r_despacho",
    "Videollamada con el estudio": "r_despacho",
    "Estudio de televisión, Westminster": "r_estudio_tv",
    "Baño de servicio, estudio de Westminster": "r_estudio_tv",
    "Pasillo del estudio, Westminster": "r_estudio_tv",
    "Puerta de Downing Street": "r_puerta_downing",
    "Set de UKN": "r_set_noticias",
    "Set de la BBC": "r_set_noticias",
    "Redacción de UKN": "r_set_noticias",
    "Puente del Milenio": "r_puente",
    "Ambulancia, puente del Milenio": "r_puente",
    "Almacén de Southwark": "r_almacen",
    "Calle de Bloomsbury": "r_calle",
    "Estudio de Bloom, Shoreditch": "r_estudio_bloom",
    "Comisaría de Paddington Green": "r_comisaria",
    # La llamada
    "Vestíbulo, frente a la segunda puerta": "museo_vestibulo",
    "Salón parroquial, grupo de duelo": "l_salon",
    "Estacionamiento del salón parroquial": "l_estacionamiento",
    "Auto, frente a las oficinas de Smithereen": "l_oficinas",
    "Carretera de vuelta a casa": "l_auto_interior",
    "Estación de Paddington": "l_auto_interior",
    "Auto, rumbo a Paddington": "l_auto_interior",
    "Carretera secundaria": "l_auto_interior",
    "Semáforo en rojo, Hillingdon": "l_auto_interior",
    "A40, dirección oeste": "l_auto_interior",
    "Acotamiento de una carretera secundaria": "l_acotamiento",
    "Acotamiento de la A40": "l_acotamiento",
    "Camino rural, Hertfordshire": "l_camino_rural",
    "Cuneta del camino rural": "l_camino_rural",
    "Auto, en mitad de un campo de trigo": "l_trigo_exterior",
    "Auto, en mitad del campo": "l_trigo_interior",
    "Cordón policial, borde del campo": "l_trigo_cordon",
    "Campo de trigo": "l_trigo_tarde",
    "Cafetería de una gasolinera, Hillingdon": "l_cafeteria",
    "Tu casa": "l_casa",
    "Bodega, Slough": "l_bodega",
    # Número desconocido
    "Vestíbulo, frente a la tercera puerta": "museo_vestibulo",
    "Habitación de Kenny": "n_habitacion",
    "Cocina": "n_cocina",
    "Puerta de casa": "n_cocina",
    "Pasillo de casa": "n_cocina",
    "Restaurante": "n_restaurante",
    "Cocina del restaurante": "n_restaurante",
    "Puerta trasera del restaurante": "n_restaurante",
    "Carretera hacia Didcot": "n_carretera",
    "Parque enlodado": "n_carretera",
    "Autobús": "n_carretera",
    "Explanada junto a un supermercado": "n_explanada",
    "Puente sobre el Támesis": "n_puente_rio",
    "Habitación 412, hotel junto a la circunvalación": "n_hotel_412",
    "Habitación 412": "n_hotel_412",
    "Teléfono": "n_hotel_412",
    "Estacionamiento del hotel, nivel -2": "n_estacionamiento",
    "Auto plateado": "n_auto_plateado",
    "Auto plateado, A34": "n_auto_plateado",
    "Calle de Hector": "n_auto_plateado",
    "Estacionamiento de una sucursal bancaria, Didcot": "n_auto_plateado",
    "Estacionamiento de la sucursal": "n_auto_plateado",
    "Glorieta de Didcot": "n_auto_plateado",
    "Gasolinera de la A34": "n_gasolinera",
    "Calle de Didcot": "n_parada",
    "Parada de autobús, Didcot": "n_parada",
    "Calle junto al hotel": "n_parada",
    "Sucursal bancaria, Didcot": "n_banco",
    "Camino hacia Wittenham Clumps": "n_sendero",
    "Sendero hacia Wittenham Clumps": "n_sendero",
    "Campo abierto, Wittenham Clumps": "n_sendero",
    "Orilla del bosque": "n_sendero",
    "Bosque de Wittenham Clumps": "n_claro",
    "Claro del bosque": "n_claro",
    "Arroyo junto al bosque": "n_arroyo",
    "Carretera junto al bosque": "n_carretera_noche",
    "Didcot": "n_carretera_noche",
    "A34, camino de Didcot": "n_carretera_noche",
    "Puerta de la comisaría de Didcot": "n_comisaria",
    "Comisaría de Didcot": "n_comisaria",
}

# Nodos que no usan el fondo de su lugar.
FONDO_POR_NODO = {
    "M023": "museo_vestibulo_vacio", "M023B": "museo_vestibulo_vacio", "M026": "museo_vestibulo_vacio",
    "F020": "museo_interruptor", "F021": "museo_interruptor", "FX1": "museo_interruptor",
    "F040": "museo_curador", "F041": "museo_curador", "F042": "museo_curador",
    "L016": "l_trigo_cordon", "L016B": "l_trigo_cordon", "L025B": "l_trigo_cordon",
    "L024": "l_trigo_exterior",
    "LE03": "l_trigo_tarde", "LE04": "l_trigo_tarde", "LE10": "l_trigo_tarde",
    "L007B": "l_bodega", "L007C": "l_bodega",
}

# Qué mostrar mientras una ilustración no exista todavía.
RESPALDOS = {
    "museo_vestibulo_vacio": "museo_vestibulo",
    "museo_cuarta_puerta": "museo_vestibulo",
    "museo_interruptor": "museo_conmutacion",
    "museo_curador": "museo_conmutacion",
    "museo_cocina_noche": "museo_calle",
    "l_trigo_cordon": "l_trigo_exterior",
    "l_trigo_tarde": "l_trigo_exterior",
    "n_sendero": "n_claro",
    "n_arroyo": "n_claro",
}


def fondo_de(nodo):
    """Identificador de la ilustración de un nodo."""
    return FONDO_POR_NODO.get(nodo["id"]) or FONDO_POR_LUGAR.get(nodo["lugar"], "negro")

# cinemáticas
#
# Una cinemática es una lista de planos. Para cada plano se reciben los siguientes parámetros:
#   fondo     ilustración, o None para pantalla negra
#   seg       duración en segundos
#   zoom      (inicial, final), donde 1.0 es la imagen completa
#   foco      ((x, y) inicial, (x, y) final) del centro del encuadre, de 0 a 1
#   textos    [(segundo, estilo, texto)] Los estilos pueden ser hora, titulo, sub, sms, grito
#   efectos   temblor, rojo, destello, ruido
#   sonido    zumbido, golpe


def _plano(fondo, seg, zoom=(1.0, 1.0), foco=((0.5, 0.5), (0.5, 0.5)), textos=(), efectos=(), sonido=None):
    return {"fondo": fondo, "seg": seg, "zoom": zoom, "foco": foco,
            "textos": list(textos), "efectos": tuple(efectos), "sonido": sonido}


def _puerta(numero, titulo):
    return [_plano("museo_vestibulo", 4.5, zoom=(1.0, 1.9), foco=((0.5, 0.5), (0.5, 0.36)),
                   textos=[(0.6, "hora", f"EXHIBICIÓN {numero}"), (1.4, "titulo", titulo)])]


# Se reproducen al entrar al nodo, antes de su texto.
CINEMATICAS_DE_ENTRADA = {
    "M000": [
        _plano(None, 6.5, sonido="zumbido", textos=[
            (0.4, "hora", "03:12"),
            (1.0, "sms", "Alguien que te conoce pensó que te gustaría."),
            (3.2, "sms", "BLACK MUSEUM. Hoy, 22:45. Entrada para una persona."),
        ]),
    ],
    "M001": [
        _plano("museo_calle", 7.0, zoom=(1.7, 1.0), foco=((0.66, 0.22), (0.5, 0.5)), textos=[
            (0.8, "hora", "22:47"),
            (2.6, "titulo", "CENTRAL TELEFÓNICA · 1931"),
            (4.6, "sub", "Hay una sola ventana encendida."),
        ]),
    ],
    "R000": _puerta(1, "EL RESCATE"),
    "L000": _puerta(2, "LA LLAMADA"),
    "N000": _puerta(3, "NÚMERO DESCONOCIDO"),
    "R001": [
        _plano(None, 2.2, textos=[(0.3, "hora", "04:12")]),
        _plano("r_dormitorio", 4.5, zoom=(1.0, 1.6), foco=((0.5, 0.5), (0.34, 0.62)),
               efectos=("temblor",), sonido="zumbido"),
    ],
    "LT01": [
        _plano("l_salon", 4.5, zoom=(1.3, 1.0), textos=[(0.5, "hora", "09:30"), (1.6, "sub", "Grupo de duelo.")]),
    ],
    "N001": [
        _plano(None, 5.0, sonido="zumbido", efectos=("ruido",), textos=[
            (0.3, "hora", "08:05"),
            (1.0, "grito", "TE VIMOS."),
            (2.4, "sms", "ANOCHE. TENEMOS EL VIDEO."),
        ]),
        _plano("n_habitacion", 4.0, zoom=(1.0, 1.7), foco=((0.5, 0.5), (0.3, 0.42))),
    ],
    "M023": [
        _plano("museo_vestibulo_vacio", 5.0, zoom=(1.0, 1.5), foco=((0.5, 0.5), (0.5, 0.62)),
               textos=[(0.6, "hora", "03:30"), (1.8, "sub", "La banca está vacía.")], sonido="zumbido"),
    ],
    "F001": [
        _plano(None, 2.0, textos=[(0.3, "hora", "03:41")]),
        _plano("museo_conmutacion", 7.0, zoom=(1.8, 1.0), foco=((0.5, 0.3), (0.5, 0.5)),
               textos=[(1.5, "titulo", "SALA DE CONMUTACIÓN")], efectos=("ruido",)),
    ],
    "FX1": [
        _plano("museo_interruptor", 2.6, zoom=(1.0, 1.5), efectos=("temblor",), sonido="golpe"),
        _plano(None, 3.2, efectos=("destello",), textos=[(0.8, "titulo", "A TODOS")]),
    ],
    "FX2": [
        _plano("museo_calle", 6.0, zoom=(1.0, 1.6), foco=((0.5, 0.5), (0.5, 0.75)),
               textos=[(0.8, "hora", "04:06"), (2.2, "sub", "Sales sabiendo.")]),
    ],
    "FX3": [
        _plano("museo_curador", 6.0, zoom=(1.0, 1.6), efectos=("ruido",),
               textos=[(0.8, "hora", "22:45"), (2.2, "sub", "La silla todavía está caliente.")]),
    ],
}

# Se reproducen después del texto, justo antes de que aparezcan las opciones.
CINEMATICAS_DE_DECISION = {
    "R007": [
        _plano("r_cobr", 4.5, zoom=(1.0, 1.7), foco=((0.5, 0.5), (0.72, 0.4)),
               textos=[(0.8, "sub", "Nadie te mira. Todos te están mirando.")]),
    ],
    "S026": [
        _plano("r_despacho", 5.0, zoom=(1.0, 1.5), textos=[
            (0.4, "hora", "14:30"),
            (1.4, "sub", "«Si a las cuatro usted no está en ese estudio…»"),
        ]),
    ],
    "S043": [
        _plano("r_estudio_tv", 4.5, zoom=(1.0, 1.9), foco=((0.5, 0.5), (0.28, 0.4)), efectos=("rojo",),
               sonido="golpe", textos=[(0.4, "hora", "16:00"), (1.6, "sub", "Se prende una luz roja.")]),
    ],
    "V017": [
        _plano("r_estudio_tv", 4.5, zoom=(1.0, 1.9), foco=((0.5, 0.5), (0.28, 0.4)), efectos=("rojo",),
               sonido="golpe", textos=[(0.4, "hora", "16:00"), (1.6, "sub", "Suena el tono. La luz roja.")]),
    ],
    "C023": [
        _plano("r_puente", 5.0, zoom=(1.8, 1.0), textos=[(0.4, "hora", "15:30"), (1.8, "sub", "En punto.")]),
    ],
    "L001B": [
        _plano("l_oficinas", 4.5, zoom=(1.0, 1.8), foco=((0.5, 0.5), (0.3, 0.75)),
               textos=[(1.2, "sub", "No la has cargado nunca.")]),
    ],
    "L014": [
        _plano("l_camino_rural", 1.6, zoom=(1.2, 1.5), efectos=("temblor",), sonido="golpe"),
        _plano("l_trigo_exterior", 5.0, zoom=(1.7, 1.0), foco=((0.65, 0.45), (0.5, 0.5)),
               textos=[(0.5, "hora", "12:12"), (2.4, "sub", "Ahora o nunca.")]),
    ],
    "L027": [
        _plano("l_trigo_interior", 4.5, zoom=(1.0, 1.7), foco=((0.5, 0.5), (0.52, 0.5)), sonido="zumbido",
               textos=[(0.4, "hora", "15:56"), (1.4, "sms", "Llamada entrante · Estados Unidos")]),
    ],
    "L035": [
        _plano("l_trigo_interior", 2.6, zoom=(1.2, 1.7), efectos=("temblor",), sonido="golpe",
               textos=[(0.5, "sub", "Y se tira sobre la pistola.")]),
    ],
    "N006": [
        _plano("n_restaurante", 5.0, zoom=(1.0, 1.4), sonido="zumbido", efectos=("temblor",), textos=[
            (0.6, "sms", "TIENES 45 MINUTOS PARA LLEGAR AQUÍ."),
            (2.6, "sms", "SI LLEGAS TARDE, EMPEZAMOS POR TU HERMANA."),
        ]),
    ],
    "N021": [
        _plano("n_banco", 5.0, zoom=(1.0, 1.6), foco=((0.5, 0.5), (0.7, 0.35)),
               textos=[(0.4, "hora", "16:00"), (1.6, "sub", "Ninguna te mira.")]),
    ],
    "N024C": [
        _plano("n_sendero", 5.0, zoom=(1.0, 1.6), foco=((0.5, 0.5), (0.5, 0.25)), sonido="zumbido",
               textos=[(0.6, "sms", "PARA. MIRA ARRIBA."), (2.6, "grito", "BAILA")]),
    ],
    "N026": [
        _plano("n_claro", 5.0, zoom=(1.6, 1.0), textos=[(0.4, "hora", "17:08"), (1.6, "sub", "Hasta que uno no se levante.")]),
    ],
    "N028B": [_plano("n_claro", 3.0, zoom=(1.2, 1.8), efectos=("temblor", "rojo"), sonido="golpe")],
    "N028C": [_plano("n_claro", 3.0, zoom=(1.2, 1.8), efectos=("temblor", "rojo"), sonido="golpe")],
    "F008": [
        _plano("museo_conmutacion", 5.0, zoom=(1.0, 1.6), foco=((0.5, 0.5), (0.5, 0.3)), efectos=("ruido",),
               textos=[(0.4, "hora", "03:57"), (1.6, "sub", "Dos, no tres.")]),
    ],
    "F021": [
        _plano("museo_interruptor", 5.0, zoom=(1.0, 1.8), textos=[(1.0, "titulo", "A TODOS"),
               (2.6, "sub", "Nunca lo ha bajado nadie.")]),
    ],
}
