"""
transformador.core
-----------------
Logica central para convertir imagenes en PDF.
"""

from __future__ import annotations

from pathlib import Path
from typing import Callable, Iterable, List, Optional, Tuple

from PIL import Image

SUPPORTED_FORMATS: Tuple[str, ...] = (".jpg", ".jpeg", ".png", ".webp", ".bmp", ".tiff")

ProgressCallback = Callable[[int, int, str, bool], None]


def get_images_from_folder(folder_path: str | Path) -> List[str]:
    """
    Obtiene todas las imagenes soportadas dentro de una carpeta.

    Args:
        folder_path: Ruta a la carpeta.

    Returns:
        Lista ordenada de rutas completas de imagenes.
    """

    folder = Path(folder_path)
    if not folder.exists():
        raise FileNotFoundError(f"La carpeta no existe: {folder}")

    files = [
        str(path)
        for path in folder.iterdir()
        if path.is_file() and path.suffix.lower() in SUPPORTED_FORMATS
    ]

    if not files:
        raise ValueError("No se encontraron imagenes compatibles en la carpeta.")

    files.sort()
    return files


def prepare_image(image_path: str | Path) -> Image.Image:
    """
    Abre y convierte una imagen a formato RGB si es necesario.

    Args:
        image_path: Ruta de la imagen.

    Returns:
        Imagen lista para PDF.
    """

    path = Path(image_path)
    try:
        with Image.open(path) as img:
            if img.mode in ("RGBA", "P"):
                return img.convert("RGB")
            return img.copy()
    except Exception as exc:  # pragma: no cover - delegamos manejo a nivel superior
        raise RuntimeError(f"No se pudo procesar {path}: {exc}") from exc


def images_to_pdf(
    image_paths: Iterable[str | Path],
    output_path: str | Path,
    progress_callback: Optional[ProgressCallback] = None,
) -> int:
    """
    Convierte multiples imagenes en un unico PDF.

    Args:
        image_paths: Lista de rutas de imagenes.
        output_path: Ruta del PDF de salida.
        progress_callback: Callback opcional (processed, total, path, ok).

    Returns:
        Cantidad de imagenes convertidas.
    """

    paths = list(image_paths)
    if not paths:
        raise ValueError("No hay imagenes para convertir.")

    processed_images: List[Image.Image] = []
    total = len(paths)

    try:
        for index, path in enumerate(paths, start=1):
            ok = True
            try:
                img = prepare_image(path)
                processed_images.append(img)
            except Exception:
                ok = False

            if progress_callback:
                progress_callback(index, total, str(path), ok)

        if not processed_images:
            raise ValueError("No hay imagenes validas para convertir.")

        first_image = processed_images[0]
        rest_images = processed_images[1:]

        first_image.save(
            str(output_path),
            save_all=True,
            append_images=rest_images,
        )

        return len(processed_images)
    finally:
        for img in processed_images:
            try:
                img.close()
            except Exception:
                pass
