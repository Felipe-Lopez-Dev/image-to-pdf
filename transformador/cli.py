"""
transformador.cli
----------------
Interfaz de linea de comandos.
"""

from __future__ import annotations

import argparse
import sys

from transformador.core import get_images_from_folder, images_to_pdf


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Convierte multiples imagenes en un unico archivo PDF.",
    )

    group = parser.add_mutually_exclusive_group(required=True)

    group.add_argument(
        "--input",
        type=str,
        help="Carpeta que contiene imagenes",
    )

    group.add_argument(
        "--files",
        nargs="+",
        help="Lista especifica de archivos de imagen",
    )

    parser.add_argument(
        "--output",
        type=str,
        required=True,
        help="Nombre del archivo PDF de salida",
    )

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    try:
        if args.input:
            image_list = get_images_from_folder(args.input)
        else:
            image_list = args.files

        print(f"\nImagenes encontradas: {len(image_list)}")

        images_to_pdf(image_list, args.output)
        print(f"\nPDF creado exitosamente: {args.output}")
        return 0

    except Exception as exc:
        print(f"\nError: {exc}")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
