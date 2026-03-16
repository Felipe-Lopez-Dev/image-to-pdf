# Transformador Formato

Convierte multiples imagenes en un unico PDF. Incluye CLI y GUI offline.

## Caracteristicas
- Soporta JPG, JPEG, PNG, WEBP, BMP, TIFF
- Convierte automaticamente imagenes RGBA o P a RGB
- Orden automatico de archivos
- CLI y GUI

## Requisitos
- Python 3.10+
- Pillow

## Instalacion

1) Crear entorno virtual
```bash
python -m venv .venv
```

2) Activar entorno
```bash
# Windows PowerShell
.\.venv\Scripts\Activate.ps1
```

3) Instalar dependencias
```bash
pip install -r requirements.txt
```

## Uso CLI

1) Convertir carpeta completa
```bash
python -m transformador --input ./imagenes --output salida.pdf
```

2) Convertir archivos especificos
```bash
python -m transformador --files img1.jpg img2.png img3.webp --output salida.pdf
```

## Uso GUI
```bash
python main.py
```

## Estructura
- `transformador/core.py` Logica central
- `transformador/cli.py` CLI
- `transformador/gui.py` GUI
- `run_cli.py` Wrapper CLI
- `main.py` Wrapper GUI

## Desarrollo
```bash
pip install -e .
```

## Licencia
MIT. Ver `LICENSE`.
