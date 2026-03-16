"""
Wrapper de compatibilidad para la CLI.

Usa el nuevo modulo `transformador.cli`.
"""

from transformador.cli import main

if __name__ == "__main__":
    raise SystemExit(main())
