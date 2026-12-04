"""Punto de inicio del programa."""
import sys
from controlador import ejecutar
from vista import mostrar_ventana

if __name__ == '__main__':
    # Permite ejecutar desde la terminal o abrir la interfaz gráfica.
    if '--sin-gui' in sys.argv:
        ejecutar()
    else:
        mostrar_ventana(ejecutar)
