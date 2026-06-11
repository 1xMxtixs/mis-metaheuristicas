# Metaheurísticas — Cuadernos del Curso

Este repositorio contiene un conjunto de cuadernos interactivos de Jupyter (Jupyter Notebooks) completamente en español, diseñados con fines pedagógicos para estudiar e implementar los algoritmos más representativos del campo de la optimización exacta y metaheurística.

Cada cuaderno incluye explicaciones conceptuales, formulaciones matemáticas detalladas, pseudocódigo y código Python puro (utilizando principalmente `NumPy` y `NetworkX`) construido desde cero para facilitar el aprendizaje y la experimentación.

## Contenido de los Cuadernos

Los cuadernos se encuentran en la carpeta [mis_metaheuristicas](mis_metaheuristicas/) y son los siguientes:

1. **Temple Simulado (Simulated Annealing)**:
   - [01_temple_simulado.ipynb](mis_metaheuristicas/01_temple_simulado.ipynb)
   - *Explicación*: Algoritmo basado en trayectoria que imita el enfriamiento termodinámico de metales para escapar de óptimos locales aceptando probabilísticamente soluciones peores a través de la regla de Metrópolis.
   - *Problemas aplicados*: Problema del Viajero (TSP) de 20 ciudades y **Problema de Coloreo de Grafos (GCP)**.

2. **Búsqueda Tabú (Tabu Search)**:
   - [02_busqueda_tabu.ipynb](mis_metaheuristicas/02_busqueda_tabu.ipynb)
   - *Explicación*: Metaheurística de trayectoria basada en vecindarios locales que utiliza una memoria de corto plazo ("lista tabú") para prohibir movimientos recientes, evitando ciclos redundantes.
   - *Problemas aplicados*: Problema del Viajero (TSP), Problema de la Mochila 0/1 y el **Problema de Asignación Cuadrática (QAP)** (con comparaciones de Hill Climbing).

3. **Algoritmos Genéticos (Genetic Algorithms)**:
   - [03_algoritmo_genetico.ipynb](mis_metaheuristicas/03_algoritmo_genetico.ipynb)
   - *Explicación*: Metaheurística poblacional inspirada en la evolución darwiniana y la selección natural, que aplica operadores de cruzamiento (crossover), mutación y elitismo.
   - *Problemas aplicados*: Problema del Viajero (TSP) (representación por permutación), Función continua de Rastrigin (representación real), y **Selección de Características en Machine Learning** (representación binaria).

4. **Colonia de Hormigas (Ant Colony Optimization - ACO)**:
   - [04_colonia_hormigas.ipynb](mis_metaheuristicas/04_colonia_hormigas.ipynb)
   - *Explicación*: Algoritmo de inteligencia de enjambre basado en el comportamiento de las hormigas al buscar caminos óptimos a través de la evaporación y el depósito de feromona.
   - *Problemas aplicados*: Problema del Viajero (TSP), Ruta más corta en un grafo, y el **Problema de Ruteo de Vehículos con Capacidad (CVRP)**.

5. **Branch and X (Bound, Cut, Price)**:
   - [05_branch_and_x.ipynb](mis_metaheuristicas/05_branch_and_x.ipynb)
   - *Explicación*: Método exacto para optimización entera que utiliza ramificación en un árbol de decisión binario, acotación matemática (cota inferior/superior) y poda de ramas ineficientes.
   - *Problemas aplicados*: Problema del Viajero (TSP) de 9 ciudades, Problema de la Mochila 0/1, lógicas de Branch & Cut y el **Problema de Cobertura Mínima de Vértices (MVCP)**.

## Instalación y Configuración

Para configurar el entorno virtual y ejecutar los cuadernos de Jupyter localmente:

1. **Crear y activar el entorno virtual**:
   ```bash
   python -m venv .venv
   # En Windows:
   .venv\Scripts\activate
   # En macOS/Linux:
   source .venv/bin/activate
   ```

2. **Instalar dependencias**:
   ```bash
   pip install numpy matplotlib networkx scikit-learn jupyter
   ```

3. **Iniciar Jupyter**:
   ```bash
   jupyter notebook
   ```
