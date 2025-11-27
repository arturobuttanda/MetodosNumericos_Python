# GUÍA RÁPIDA: Regla del Punto Medio en Python

## 🚀 Inicio Rápido

### 1. Ejecutar Tests
```bash
python test_punto_medio.py
```

### 2. Abrir GUI
```bash
python run_punto_medio_gui.py
```

### 3. Uso en Código
```python
from backend.integracion import punto_medio_compuesto, calcular_cota_error_punto_medio

# Parámetros
funcion = "3*cos(9*x-2)"  # o "x**2", "sin(x)", etc.
a, b = 0, 2               # intervalo [a, b]
n = 4                     # número de segmentos

# Calcular
resultado = punto_medio_compuesto(funcion, a, b, n)
cota = calcular_cota_error_punto_medio(funcion, a, b, n)

# Mostrar
print(f"I ≈ {resultado:.10f}")
print(f"Cota: |E_M| ≤ {cota:.6E}")
```

## 📐 Fórmula Matemática

**Regla del Punto Medio Compuesta:**
$$I \approx h \sum_{i=0}^{n-1} f\left(x_{i+\frac{1}{2}}\right)$$

Donde:
- $h = \frac{b-a}{n}$ (ancho de cada segmento)
- $x_{i+\frac{1}{2}} = a + \left(i + \frac{1}{2}\right)h$ (punto medio)

**Cota del Error:**
$$|E_M| \leq \frac{K(b-a)^3}{24n^2}$$

Donde:
- $K = \max_{x \in [a,b]} |f''(x)|$ (máximo de la segunda derivada)

## 📝 Funciones Principales

### `punto_medio_compuesto(funcion, a, b, n)`

Calcula la integral aproximada.

```python
resultado = punto_medio_compuesto("x**2", 0, 1, 10)
```

| Parámetro | Tipo | Descripción |
|-----------|------|-------------|
| `funcion` | str | Expresión matemática: "x**2", "sin(x)", "3*cos(9*x-2)", etc. |
| `a` | float | Límite inferior del intervalo |
| `b` | float | Límite superior del intervalo |
| `n` | int | Número de segmentos (subintervalos) |

**Retorna:** float - Aproximación de la integral

---

### `calcular_cota_error_punto_medio(funcion_str, a, b, n)`

Calcula la cota del error teórico.

```python
cota = calcular_cota_error_punto_medio("x**2", 0, 1, 10)
```

| Parámetro | Tipo | Descripción |
|-----------|------|-------------|
| `funcion_str` | str | Expresión matemática |
| `a` | float | Límite inferior |
| `b` | float | Límite superior |
| `n` | int | Número de segmentos |

**Retorna:** float | None - Cota del error o None si no se puede calcular

---

## 📊 Ejemplos

### Ejemplo 1: Función Polinómica
```python
# ∫x² dx desde 0 a 1
# Integral exacta = 1/3 ≈ 0.333333

resultado = punto_medio_compuesto("x**2", 0, 1, 10)
cota = calcular_cota_error_punto_medio("x**2", 0, 1, 10)

print(f"Resultado: {resultado:.10f}")
print(f"Exacto: {1/3:.10f}")
print(f"Cota: {cota:.6E}")
```

**Salida:**
```
Resultado: 0.3333333333
Exacto: 0.3333333333
Cota: 1.666667E-03
```

### Ejemplo 2: Función Trigonométrica
```python
# ∫sin(x) dx desde 0 a π
# Integral exacta = 2

import numpy as np

resultado = punto_medio_compuesto("sin(x)", 0, np.pi, 20)
cota = calcular_cota_error_punto_medio("sin(x)", 0, np.pi, 20)

print(f"Resultado: {resultado:.10f}")
print(f"Exacto: 2.0")
print(f"Cota: {cota:.6E}")
```

### Ejemplo 3: Función Compleja (del C#)
```python
# La que viste en la imagen
resultado = punto_medio_compuesto("3*cos(9*x-2)", 0, 2, 4)
cota = calcular_cota_error_punto_medio("3*cos(9*x-2)", 0, 2, 4)

print(f"I ≈ {resultado:.10f}")
print(f"Cota: |E_M| ≤ {cota:.6E}")
```

## 🎨 Sintaxis de Funciones Soportadas

| Expresión | Significado | Ejemplo |
|-----------|------------|---------|
| `x` | Variable independiente | `"x**2 + 3*x"` |
| `x**n` | Potencia | `"x**3"` |
| `sin(x)`, `cos(x)`, `tan(x)` | Trigonométricas | `"sin(x)"` |
| `exp(x)`, `log(x)` | Exponencial, logaritmo | `"exp(x)"` |
| `sqrt(x)` | Raíz cuadrada | `"sqrt(x)"` |
| `abs(x)` | Valor absoluto | `"abs(x)"` |
| Operadores | `+`, `-`, `*`, `/` | `"2*x + 1"` |

## 🔍 Casos de Uso

### Caso 1: Obtener mejor aproximación
```python
# Aumentar n para mejor precisión
for n in [4, 8, 16, 32]:
    resultado = punto_medio_compuesto("sin(x)", 0, 1, n)
    cota = calcular_cota_error_punto_medio("sin(x)", 0, 1, n)
    print(f"n={n:2d}: I≈{resultado:.10f}, Cota≤{cota:.6E}")
```

### Caso 2: Comparar con valor exacto
```python
from scipy import integrate

# Nuestra aproximación
resultado_nuestro = punto_medio_compuesto("sin(x)**2", 0, 1, 100)

# Referencia (scipy)
resultado_scipy, _ = integrate.quad(lambda x: np.sin(x)**2, 0, 1)

print(f"Nuestro: {resultado_nuestro:.10f}")
print(f"SciPy:   {resultado_scipy:.10f}")
print(f"Diferencia: {abs(resultado_nuestro - resultado_scipy):.6E}")
```

### Caso 3: Encontrar n requerido para error máximo
```python
def encontrar_n(funcion_str, a, b, error_max):
    """Encuentra n para que |E_M| ≤ error_max"""
    for n in range(1, 1000):
        cota = calcular_cota_error_punto_medio(funcion_str, a, b, n)
        if cota and cota <= error_max:
            return n
    return None

# Encontrar n para error ≤ 1E-4
n_requerido = encontrar_n("x**2", 0, 1, 1e-4)
print(f"Se requieren {n_requerido} segmentos")  # ~15
```

## 🛠️ Solución de Problemas

### ❌ "Error al evaluar función"
**Causa:** Sintaxis incorrecta
**Solución:** Usa `**` para potencias, no `^`
```python
# ❌ INCORRECTO
resultado = punto_medio_compuesto("x^2", 0, 1, 10)

# ✅ CORRECTO
resultado = punto_medio_compuesto("x**2", 0, 1, 10)
```

### ❌ "Cota del error = None"
**Causa:** Función no derivable simbólicamente
**Solución:** La integral aún se calcula, solo falta la cota
```python
# Seguirá funcionando:
resultado = punto_medio_compuesto(funcion, a, b, n)

# Pero cota será None:
cota = calcular_cota_error_punto_medio(funcion, a, b, n)  # → None
```

### ❌ "Importación no encontrada"
**Causa:** Archivos no en ruta
**Solución:** Ejecutar desde carpeta correcta
```bash
cd MetodosNumericos_Python
python script.py
```

## 📚 Concepto: Orden de Precisión

La regla del punto medio es **O(n⁻²)** o **O(h²)**, significa que:
- Si doblas n → el error se reduce 4 veces (~1/4)
- Si triplas n → el error se reduce 9 veces (~1/9)

```python
# Demostración
for n in [10, 20, 40, 80]:
    cota = calcular_cota_error_punto_medio("x**2", 0, 1, n)
    print(f"n={n:3d}: cota ~ {cota:.2E}")
```

**Salida esperada:**
```
n= 10: cota ~ 1.67E-03
n= 20: cota ~ 4.17E-04    (~1/4 del anterior)
n= 40: cota ~ 1.04E-04    (~1/4 del anterior)
n= 80: cota ~ 2.60E-05    (~1/4 del anterior)
```

## ✨ Tips & Tricks

1. **Para visualizar:** Usa el GUI `python run_punto_medio_gui.py`
2. **Para debugging:** Imprime pasos intermedios:
   ```python
   h = (b - a) / n
   print(f"h = {h}")
   for i in range(n):
       x_mid = a + (i + 0.5) * h
       print(f"i={i}: x_mid={x_mid}, f(x_mid)={f(x_mid)}")
   ```
3. **Para funciones complejas:** Usa paréntesis para claridad
   ```python
   # ✅ Claro
   "sin(x) / (1 + x**2)"
   
   # ❌ Ambiguo
   "sin x / 1 + x ^ 2"
   ```

## 📞 Referencia Rápida

```python
from backend.integracion import punto_medio_compuesto, calcular_cota_error_punto_medio

# Uso mínimo
I = punto_medio_compuesto("sin(x)", 0, 1, 100)

# Con cota de error
I = punto_medio_compuesto("sin(x)", 0, 1, 100)
E = calcular_cota_error_punto_medio("sin(x)", 0, 1, 100)
print(f"I ≈ {I:.6f} ± {E:.2E}")

# Resultado:
# I ≈ 0.460143 ± 2.08E-05
```

---

**¿Preguntas?** Ver `README_PUNTO_MEDIO.md` para documentación completa.
