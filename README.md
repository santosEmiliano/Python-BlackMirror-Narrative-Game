# Black Museum

Juego narrativo de decisiones, basado en tres episodios de *Black Mirror*. Proyecto final de Programación en Python.

## Jugar

Requiere Python 3.10 o más nuevo. Probado con Python 3.12 en macOS y Python 3.13 en Windows. Instrucciones detalladas en `INSTRUCCIONES.txt`.

```
pip install -r requirements.txt
python jugar.py
```

Se abre una ventana con menú, fondos ilustrados y cinemáticas. Sin pygame instalado, el juego corre igual en la terminal y no hace falta instalar nada.

- `python jugar.py --terminal` juega en la terminal aunque haya pygame.
- `python jugar.py --sin-tiempo` quita las cuentas regresivas.
- `python jugar.py --borrar-progreso` olvida los finales descubiertos.

En la ventana: clic, Espacio o Enter para avanzar; clic o las teclas 1 a 9 para elegir; Esc para la pausa; F11 para pantalla completa.

## Estructura

| Ruta | Qué contiene |
|---|---|
| `historia/*.md` | La historia, en el formato del apéndice A de la propuesta |
| `historia/historia.json` | El árbol que lee el juego. Se genera, no se edita a mano |
| `herramientas/arbol.py` | Valida la historia y genera el JSON y el visor |
| `arbol_de_decisiones.html` | Visor del árbol completo |
| `docs/esquema/` | Esquema de rutas y finales en imágenes, general y por capítulo |
| `docs/reporte_tecnico.md` | Explicación técnica y evidencia de la lista de cotejo (también en `.docx`) |
| `herramientas/demo_rutas.py` | Juega tres partidas solas y compara sus finales |
| `juego/` | El motor y la interfaz de terminal |
| `juego/grafica/` | La ventana: escenas, menú y cinemáticas |
| `assets/fondos/` | Las ilustraciones y `prompts.json`, con el prompt de cada una |
| `tests/` | Pruebas del motor |
| `docs/propuesta_historia.md` | La propuesta completa |

## Desarrollo

Después de editar la historia:

```
python herramientas/arbol.py
python -m unittest
```
