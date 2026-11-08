# Black Museum

Juego narrativo de decisiones para la terminal, basado en tres episodios de *Black Mirror*. Proyecto final de Programación en Python.

## Jugar

Probado con Python 3.13 en Windows. No hay nada que instalar.

```
python jugar.py
```

- `python jugar.py --sin-tiempo` quita las cuentas regresivas.
- `python jugar.py --borrar-progreso` olvida los finales descubiertos.

**Aviso de contenido:** incluye violencia gráfica, suicidio, abuso sexual infantil mencionado sin descripciones y una exigencia sexual humillante que no se describe.

## Estructura

| Ruta | Qué contiene |
|---|---|
| `historia/*.md` | La historia, en el formato del apéndice A de la propuesta |
| `historia/historia.json` | El árbol que lee el juego. Se genera, no se edita a mano |
| `herramientas/arbol.py` | Valida la historia y genera el JSON y el visor |
| `arbol_de_decisiones.html` | Visor del árbol completo |
| `juego/` | El motor y la interfaz de terminal |
| `tests/` | Pruebas del motor |
| `docs/propuesta_historia.md` | La propuesta completa |

## Desarrollo

Después de editar la historia:

```
python herramientas/arbol.py
python -m unittest
```
