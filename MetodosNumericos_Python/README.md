# Métodos Numéricos - Python

Aplicación de escritorio para resolver problemas de métodos numéricos implementada en Python con Tkinter.

## 🚀 Características

- **Ecuaciones:** Bisección, Falsa Posición, Newton-Raphson, Secante, Punto Fijo, Müller
- **Integración:** Trapecio, Simpson 1/3, Simpson 3/8, Punto Medio, Romberg, Cuadratura Gaussiana, Cuadratura Adaptativa
- **Interpolación:** Lagrange, Diferencias Divididas, Newton Diferencias Finitas, Neville, Derivada Interpolante
- **Derivación:** 2 puntos, 3 puntos, 5 puntos, Richardson
- **Exportación a Excel:** Todos los métodos permiten exportar resultados completos con gráficas

## 📦 Instalación

1. Clona el repositorio:
```bash
git clone <tu-repositorio>
cd MetodosNumericos_Python
```

2. Instala las dependencias:
```bash
pip install -r requirements.txt
```

## ▶️ Uso

Ejecuta la aplicación principal:
```bash
python main.py
```

## 📚 Estructura del Proyecto

```
MetodosNumericos_Python/
├── backend/          # Lógica de los métodos numéricos
├── gui/             # Interfaces gráficas (Tkinter)
│   ├── ecuaciones/
│   ├── integracion/
│   ├── interpolacion/
│   └── derivacion/
├── otros/           # Documentación y tests
├── main.py          # Punto de entrada
└── requirements.txt # Dependencias
```

## 🛠️ Tecnologías

- **Python 3.x**
- **Tkinter** (GUI)
- **NumPy** (cálculos numéricos)
- **SymPy** (cálculo simbólico)
- **Matplotlib** (gráficas)
- **XlsxWriter** (exportación a Excel)

## 📄 Licencia

Este proyecto es de código abierto para fines educativos.
