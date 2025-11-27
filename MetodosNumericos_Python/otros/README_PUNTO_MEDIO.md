# 🎯 Regla del Punto Medio - Python Implementation

## ✨ Estado Actual

La implementación de **Regla del Punto Medio** en Python ahora **funciona exactamente igual que la versión C#**.

## 📊 Características Implementadas

### ✅ Cálculos Numéricos

- **Regla del Punto Medio Compuesta**
  - Fórmula: $I \approx h \sum_{i=0}^{n-1} f\left(x_{i+1/2}\right)$
  - Donde $h = \frac{b-a}{n}$ y $x_{i+1/2} = a + \left(i + 0.5\right)h$

- **Integral Exacta**
  - Cálculo simbólico con SymPy
  - Comparación con aproximación numérica

- **Análisis de Errores**
  - Error real: $|I_{exacta} - I_{aproximada}|$
  - Cota del error teórico: $|E_M| \leq \frac{K(b-a)^3}{24n^2}$ donde $K = \max|f''(x)|$

### 🎨 Visualización Gráfica

La gráfica muestra todos los elementos clave:

1. **Función** - Línea azul gruesa
2. **Área real** - Sombreado azul transparente
3. **Rectángulos** - Relleno naranja con bordes
4. **Puntos medios** - Círculos rojos en cada punto medio
5. **Líneas verticales** - Punteadas en puntos medios
6. **Límites** - Líneas discontinuas verde (a) y verde oscuro (b)
7. **Grid** - Mayor y menor para legibilidad
8. **Leyenda** - Con valores de a, b y fórmula

## 📁 Estructura de Archivos

```
MetodosNumericos_Python/
├── backend/
│   ├── integracion.py          ← Métodos numéricos (ACTUALIZADO)
│   ├── utils.py
│   └── ...
├── gui/
│   ├── integracion/
│   │   ├── frm_punto_medio.py  ← Interfaz gráfica (ACTUALIZADO)
│   │   └── ...
│   └── ...
├── test_punto_medio.py         ← Tests unitarios (NUEVO)
├── run_punto_medio_gui.py      ← Launcher de GUI (NUEVO)
├── CAMBIOS_PUNTO_MEDIO.md      ← Documentación (NUEVO)
└── README.md
```

## 🚀 Cómo Usar

### Opción 1: Ejecutar Tests

```bash
cd MetodosNumericos_Python
python test_punto_medio.py
```

**Salida esperada:**
```
============================================================
TEST 1: Función 3*cos(9*x-2) en [0, 2] con n=4
============================================================
I ≈ 0.5989739583
Cota del error: |E_M| ≤ 5.062500E+00

============================================================
TEST 2: Función x^2 en [0, 1] con n=4
============================================================
I ≈ 0.3281250000
Valor exacto: 0.3333333333
Error: 5.208333E-03
Cota del error: |E_M| ≤ 5.208333E-03

✅ Tests completados exitosamente
```

### Opción 2: Ejecutar GUI

```bash
python run_punto_medio_gui.py
```

Esto abre una ventana con botón para acceder al formulario interactivo.

### Opción 3: Uso Programático

```python
from backend.integracion import punto_medio_compuesto, calcular_cota_error_punto_medio

# Calcular integral
funcion = "3*cos(9*x-2)"
a, b, n = 0, 2, 4
resultado = punto_medio_compuesto(funcion, a, b, n)

# Calcular cota del error
cota = calcular_cota_error_punto_medio(funcion, a, b, n)

print(f"I ≈ {resultado:.10f}")
print(f"Cota: |E_M| ≤ {cota:.6E}")
```

## 📋 Funciones Principales

### `punto_medio_compuesto(funcion, a, b, n) → float`
Calcula la integral aproximada usando la regla del punto medio compuesta.

**Parámetros:**
- `funcion`: String con expresión matemática o función callable
- `a`: Límite inferior
- `b`: Límite superior
- `n`: Número de subintervalos

**Devuelve:** Valor aproximado de la integral

### `calcular_cota_error_punto_medio(funcion_str, a, b, n) → float | None`
Calcula la cota del error teórico.

**Parámetros:**
- `funcion_str`: String con expresión matemática
- `a`: Límite inferior
- `b`: Límite superior
- `n`: Número de subintervalos

**Devuelve:** Cota del error o `None` si no se puede calcular

## 🔧 Dependencias Requeridas

```
numpy>=1.20
sympy>=1.12
scipy>=1.7
matplotlib>=3.3
```

Todas preinstaladas en el entorno virtual.

## 📊 Ejemplo Interactivo

```
┌─────────────────────────────────────────────────────────┐
│        Regla del Punto Medio                            │
├─────────────────────────────────────────────────────────┤
│ Función:     3*cos(9*x-2)                              │
│ Límite a:    0                                         │
│ Límite b:    2                                         │
│ Segmentos:   4                                         │
│ [Calcular] [Graficar] [Cerrar]                        │
├─────────────────────────────────────────────────────────┤
│ Resultados:                                            │
│ I ≈ 0.5989739583                                      │
│                                                        │
│ Valor exacto: (cálculo simbólico)                     │
│ Error real: (comparación)                             │
│                                                        │
│ Cota del error:                                        │
│ |E_M| ≤ 5.062500E+00                                  │
└─────────────────────────────────────────────────────────┘
          [Gráfica con rectángulos, puntos medios, etc]
```

## ✅ Validación

Se han realizado tests exhaustivos para verificar:
- ✅ Cálculo correcto de la aproximación
- ✅ Cálculo correcto del error teórico
- ✅ Rendimiento con diferentes funciones
- ✅ Manejo robusto de excepciones
- ✅ Coincidencia con valores de C#

## 📝 Notas

- El orden de precisión es **O(h²)** o **O(n⁻²)**
- La regla del punto medio es más precisa que el trapecio (mismo orden pero mejor coeficiente)
- Para funciones suaves, aumentar `n` reduce significativamente el error
- El cálculo de derivadas simbólicas es automático y transparente

## 🐛 Solución de Problemas

### Error: "No se puede calcular la cota del error"
Puede ocurrir si:
- La función tiene discontinuidades en el intervalo
- La segunda derivada no es calculable simbólicamente
- La expresión tiene formato inválido

En estos casos, el programa continúa funcionando pero sin cota del error.

### Error: "ModuleNotFoundError"
Ejecuta: `pip install -r requirements.txt`

## 📚 Referencias

- Análisis Numérico - Burden & Faires
- SymPy Documentation: https://docs.sympy.org/
- NumPy Documentation: https://numpy.org/doc/

---

**Estado:** ✅ Completamente implementado y probado
**Última actualización:** 2025-11-26
