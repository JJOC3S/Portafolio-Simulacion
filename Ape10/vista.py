"""Vista: tabla, archivos y gráficas de las distribuciones."""
from pathlib import Path
import numpy as np
import pandas as pd
from matplotlib.figure import Figure


def crear_grafica(nombre, teorica, muestras, fila):
    figura = Figure(figsize=(8, 4.5), layout='tight')
    eje = figura.subplots()
    # Poisson es discreta: se compara el histograma con la función de masa.
    if nombre == 'Poisson':
        valores = np.arange(0, int(max(muestras))+2)
        eje.hist(muestras, bins=np.arange(-.5, valores[-1]+1.5), density=True,
                 alpha=.6, label='Histograma')
        eje.stem(valores, teorica.pmf(valores), linefmt='C1-', markerfmt='C1o',
                 basefmt=' ', label='Masa teórica')
        eje.set_ylabel('Probabilidad')
    # Las distribuciones continuas usan un histograma normalizado y una densidad.
    else:
        valores = np.linspace(min(muestras), max(muestras), 500)
        eje.hist(muestras, bins=48, density=True, alpha=.6, label='Histograma')
        eje.plot(valores, teorica.pdf(valores), label='Densidad teórica')
        eje.set_ylabel('Densidad')
    # Las líneas verticales permiten comparar ambas medias.
    eje.axvline(fila['Media teórica'], color='green', linestyle='--', label='Media teórica')
    eje.axvline(fila['Media experimental'], color='purple', linestyle=':', label='Media experimental')
    eje.set(title=nombre, xlabel='Valor de la variable')
    eje.grid(alpha=.2)
    eje.legend()
    return figura


def guardar_resultados(resultados):
    # Guarda las nueve gráficas y una sola tabla CSV.
    carpeta = Path('resultados')
    (carpeta/'graficas').mkdir(parents=True, exist_ok=True)
    filas = []
    for nombre, teorica, muestras, fila in resultados:
        filas.append(fila)
        figura = crear_grafica(nombre, teorica, muestras, fila)
        figura.savefig(carpeta/'graficas'/f'{nombre.lower().replace(" ", "_")}.png', dpi=140)
    tabla = pd.DataFrame(filas)
    tabla.to_csv(carpeta/'comparacion.csv', index=False, float_format='%.6f')
    return tabla


def mostrar_ventana(ejecutar):
    import tkinter as tk
    from tkinter import ttk, messagebox
    from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

    # Configura la ventana y los controles de entrada.
    ventana = tk.Tk()
    ventana.title('Práctica 10 - Distribuciones de probabilidad')
    ventana.geometry('1000x750')
    resultados = []
    panel = ttk.Frame(ventana)
    panel.pack(fill='x', padx=12, pady=10)
    ttk.Label(panel, text='Muestras:').pack(side='left')
    cantidad = ttk.Entry(panel, width=10)
    cantidad.insert(0, '10000')
    cantidad.pack(side='left', padx=5)
    ttk.Label(panel, text='Semilla:').pack(side='left')
    semilla = ttk.Entry(panel, width=10)
    semilla.insert(0, '2026')
    semilla.pack(side='left', padx=5)
    # Tabla de resultados y espacio para mostrar la gráfica seleccionada.
    columnas = ('Distribución', 'Media T', 'Media E', 'Varianza T', 'Varianza E', 'Aceptación %')
    tabla = ttk.Treeview(ventana, columns=columnas, show='headings', height=9)
    for columna in columnas:
        tabla.heading(columna, text=columna)
        tabla.column(columna, width=140, anchor='center')
    tabla.pack(fill='x', padx=12)
    grafica = ttk.Frame(ventana)
    grafica.pack(fill='both', expand=True)
    estado = ttk.Label(ventana, text='Genera las muestras y selecciona una distribución.')
    estado.pack(pady=5)

    # Actualiza la gráfica cuando el usuario selecciona una distribución.
    def mostrar(evento=None):
        if not tabla.selection():
            return
        for elemento in grafica.winfo_children():
            elemento.destroy()
        datos = resultados[int(tabla.selection()[0])]
        lienzo = FigureCanvasTkAgg(crear_grafica(*datos), master=grafica)
        lienzo.draw()
        lienzo.get_tk_widget().pack(fill='both', expand=True)

    # Ejecuta la simulación con los datos ingresados y actualiza la tabla.
    def generar():
        try:
            nuevos = ejecutar(int(cantidad.get()), int(semilla.get()))
            resultados[:] = nuevos
            for elemento in tabla.get_children():
                tabla.delete(elemento)
            for indice, (_, _, _, fila) in enumerate(resultados):
                claves = ['Media teórica', 'Media experimental', 'Varianza teórica',
                          'Varianza experimental', 'Aceptación experimental (%)']
                tabla.insert('', 'end', iid=str(indice), values=[fila['Distribución']] +
                             [f'{fila[clave]:.4f}' for clave in claves])
            tabla.selection_set('0')
            mostrar()
            estado.config(text='CSV y nueve gráficas guardados en resultados/.')
        except (ValueError, OSError) as error:
            messagebox.showerror('Error', str(error))

    # Conecta el botón y la selección de la tabla con sus funciones.
    ttk.Button(panel, text='Generar', command=generar).pack(side='left', padx=10)
    tabla.bind('<<TreeviewSelect>>', mostrar)
    ventana.mainloop()
