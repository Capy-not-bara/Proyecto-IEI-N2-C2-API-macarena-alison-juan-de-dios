"""Punto de entrada de la aplicación JSONPlaceholder."""

from presentacion import menu_principal

try:
    menu_principal()
except (EOFError, KeyboardInterrupt):
    print("\nSaliendo del programa.")