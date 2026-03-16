# AGENTS

Guia rapida para agentes que colaboran en este repositorio.

## Contexto
Proyecto en Python para convertir multiples imagenes en un unico PDF. Incluye CLI y GUI.

## Estructura
- `transformador/` paquete principal
- `transformador/core.py` logica central
- `transformador/cli.py` CLI
- `transformador/gui.py` GUI
- `run_cli.py` wrapper CLI
- `main.py` wrapper GUI

## Requisitos
- Python 3.10+
- Dependencias en `requirements.txt`

## Entorno
```bash
python -m venv .venv
# Windows PowerShell
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Uso rapido
```bash
python -m transformador --input ./imagenes --output salida.pdf
python -m transformador --files img1.jpg img2.png --output salida.pdf
python main.py
```

## Convenciones
- Mantener funciones pequenas y con docstrings.
- Evitar dependencias innecesarias.
- Preferir cambios compatibles con Windows.

## Tests
Actualmente no hay suite de tests.

## Versionado
- Changelog en `CHANGELOG.md`.
- Version en `pyproject.toml`.

## Licencia
MIT. Ver `LICENSE`.
