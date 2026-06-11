"""Utilidades compartidas para los notebooks del curso de metaheurísticas.

Cada notebook aborda el *mismo* problema del Viajero (Traveling Salesman Problem - TSP)
para que los diferentes métodos (Temple Simulado, Búsqueda Tabú, Colonia de Hormigas,
Algoritmo Genético, Branch & Bound) puedan compararse en igualdad de condiciones.

La instancia del problema está completamente determinada por una semilla aleatoria (seed),
lo que garantiza la reproducibilidad de las coordenadas de las ciudades y los resultados.
"""

from __future__ import annotations

import numpy as np
import matplotlib.pyplot as plt


# --------------------------------------------------------------------------- #
# Generación de la instancia del problema del Viajero (TSP)
# --------------------------------------------------------------------------- #

def crear_instancia_tsp(n: int = 20, semilla: int = 42) -> np.ndarray:
    """Retorna una matriz de dimensiones ``(n, 2)`` con coordenadas de ciudades en el plano [0, 1]x[0, 1].

    Parámetros
    ----------
    n : int
        Número de ciudades en el problema. Por defecto es 20.
    semilla : int
        Semilla para el generador aleatorio; fijarla permite reproducir las mismas
        ciudades en todos los notebooks para realizar comparaciones válidas.
    """
    rng = np.random.default_rng(semilla)
    return rng.random((n, 2))


def matriz_distancias(coordenadas: np.ndarray) -> np.ndarray:
    """Calcula la matriz simétrica completa de distancias euclidianas entre las ciudades.

    ``D[i, j]`` representa la distancia en línea recta entre la ciudad ``i`` y la ciudad ``j``.
    """
    # Usamos broadcasting en NumPy para calcular la distancia euclidiana de forma eficiente
    diferencias = coordenadas[:, None, :] - coordenadas[None, :, :]
    return np.sqrt((diferencias ** 2).sum(axis=-1))


def longitud_ruta(ruta: np.ndarray | list[int], D: np.ndarray) -> float:
    """Calcula la longitud total de una ruta *cerrada* que visita cada ciudad una vez y regresa al inicio.

    ``ruta`` es una permutación de ``range(n)`` que representa el orden de visita.
    Se incluye explícitamente el tramo de regreso desde la última ciudad hacia la primera.
    """
    ruta = np.asarray(ruta, dtype=int)
    # np.roll con -1 desplaza los elementos a la izquierda, indicando el sucesor de cada ciudad
    siguiente = np.roll(ruta, -1)
    return float(D[ruta, siguiente].sum())


# --------------------------------------------------------------------------- #
# Funciones auxiliares para visualización gráfica
# --------------------------------------------------------------------------- #

def graficar_ruta(coordenadas: np.ndarray, ruta, titulo: str = "Ruta", ax=None):
    """Dibuja las ciudades en el mapa y la línea del recorrido que las conecta en el orden indicado."""
    if ax is None:
        _, ax = plt.subplots(figsize=(5, 5))
    
    ruta = np.asarray(ruta, dtype=int)
    # Concatenamos el inicio al final para cerrar visualmente el ciclo en el gráfico
    bucle = np.concatenate([ruta, ruta[:1]])
    
    # Dibujar las conexiones en azul y los puntos de las ciudades en rojo
    ax.plot(coordenadas[bucle, 0], coordenadas[bucle, 1], "-", color="tab:blue", zorder=1)
    ax.scatter(coordenadas[:, 0], coordenadas[:, 1], color="tab:red", zorder=2)
    
    # Anotar el índice de cada ciudad para identificar el recorrido
    for i, (x, y) in enumerate(coordenadas):
        ax.annotate(str(i), (x, y), textcoords="offset points",
                    xytext=(4, 4), fontsize=8)
        
    ax.set_title(titulo)
    ax.set_aspect("equal")
    ax.set_xlabel("Eje X")
    ax.set_ylabel("Eje Y")
    return ax


def graficar_convergencia(historial, titulo: str = "Convergencia del Algoritmo",
                         etiqueta_y: str = "Longitud de la mejor ruta", ax=None, etiqueta=None):
    """Grafica la evolución del mejor valor de la función objetivo a lo largo de las iteraciones."""
    if ax is None:
        _, ax = plt.subplots(figsize=(6, 4))
    
    ax.plot(historial, label=etiqueta)
    ax.set_title(titulo)
    ax.set_xlabel("Iteración")
    ax.set_ylabel(etiqueta_y)
    ax.grid(True, alpha=0.3)
    if etiqueta is not None:
        ax.legend()
    return ax
