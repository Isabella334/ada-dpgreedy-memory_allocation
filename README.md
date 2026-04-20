# Virtual Machine Memory Allocation (0/1 Knapsack - DP)

Este proyecto implementa un algoritmo de programación dinámica para resolver el problema
de asignación de memoria de máquinas virtuales (VMs), modelado como el problema clásico
de la mochila 0/1.

---

## 📌 Descripción del problema

Se tiene un servidor con capacidad máxima de memoria **W**, y un conjunto de **n**
máquinas virtuales (VMs). Cada VM \(i\) tiene:

- \(w_i\): memoria requerida  
- \(v_i\): valor computacional  

Las VMs son indivisibles (0/1), es decir, se seleccionan completamente o no se seleccionan.

## ⚙️ Algoritmo implementado

- Se construye una tabla `dp[i][c]`
- Cada celda representa el valor máximo usando las primeras \(i\) VMs y capacidad \(c\)
- Se evalúan dos opciones:
  - Incluir la VM
  - No incluirla

### 📊 Complejidad

- **Tiempo:** \(O(nW)\)


---

## 📂 Casos de prueba

Los archivos en `examples/` están diseñados para validar distintos aspectos del algoritmo
y su relación con la teoría desarrollada en el documento.

---

### 🔹 `example_input.txt`
Caso base general del problema.

- Demuestra una ejecución estándar del algoritmo
- Se obtiene una combinación óptima no trivial

---

### 🔹 `case_base.txt`
Caso base de la recurrencia.

- Capacidad \(W = 0\)
- Resultado esperado: valor = 0
- No se seleccionan VMs

👉 Valida la condición base de programación dinámica

---

### 🔹 `case_no_fit.txt`
Caso donde ninguna VM es factible.

- Todas las VMs tienen \(w_i > W\)
- Resultado esperado: valor = 0

👉 Valida el caso \(w_i > c\)

---

### 🔹 `case_greedy_fail.txt`
Caso diseñado para mostrar que un enfoque greedy falla.

- Elegir la VM de mayor valor individual NO es óptimo
- La mejor solución requiere combinar varias VMs

👉 Justifica el uso de programación dinámica sobre heurísticas greedy

---

### 🔹 `case_optimal_combo.txt`
Caso donde la solución óptima requiere evaluar múltiples combinaciones.

- No es evidente cuál es la mejor elección
- El algoritmo debe comparar alternativas

👉 Valida la correcta evaluación de decisiones en DP

---

## ▶️ Ejecución

Desde la carpeta `src/`:

```bash
python3 main.py
```

El programa ejecuta automáticamente todos los casos de prueba y muestra:

- Valor máximo alcanzado
- VMs seleccionadas
- Memoria utilizada
- Detalle de cada VM
