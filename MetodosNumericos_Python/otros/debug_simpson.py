
import numpy as np
import sympy as sp

def simpson_13_compuesto(f, a, b, n):
    h = (b - a) / n
    x = np.linspace(a, b, n + 1)
    y = f(x)
    
    suma_impares = sum(y[1:n:2])
    suma_pares = sum(y[2:n-1:2])
    
    integral = (h / 3) * (y[0] + 4 * suma_impares + 2 * suma_pares + y[n])
    return integral

def analyze():
    # Parameters
    func_str = "cos(8*x + 4)"
    a = 0
    b = 2
    n = 4
    
    # 1. Numerical Approximation
    f_np = lambda x: np.cos(8*x + 4)
    approx = simpson_13_compuesto(f_np, a, b, n)
    print(f"Approximation (Simpson 1/3, n={n}): {approx}")
    
    # 2. Exact Integral
    x = sp.Symbol('x')
    expr = sp.cos(8*x + 4)
    integral_expr = sp.integrate(expr, x)
    exact_val = float(integral_expr.subs(x, b) - integral_expr.subs(x, a))
    print(f"Exact Integral: {exact_val}")
    
    # 3. Real Error
    error_real = abs(exact_val - approx)
    print(f"Real Error (|Exact - Approx|): {error_real}")
    
    # 4. Theoretical Error Bound
    # Et <= ((b-a) * h^4 / 180) * max|f''''(x)|
    h = (b - a) / n
    d4_expr = sp.diff(expr, x, 4)
    print(f"4th Derivative: {d4_expr}")
    
    # Find max of 4th derivative in [a, b]
    # f''''(x) = 4096 * cos(8x + 4)
    # Max value of cos is 1. So max value is 4096.
    max_d4 = 4096
    
    error_bound = ((b - a) * h**4 / 180) * max_d4
    print(f"Theoretical Error Bound (Manual Max=4096): {error_bound}")
    
    # Check max at nodes only (in case C# does that)
    nodes = np.linspace(a, b, n+1)
    d4_func = sp.lambdify(x, d4_expr, 'numpy')
    d4_at_nodes = np.abs(d4_func(nodes))
    max_at_nodes = np.max(d4_at_nodes)
    error_bound_nodes = ((b - a) * h**4 / 180) * max_at_nodes
    print(f"Theoretical Error Bound (Max at Nodes={max_at_nodes}): {error_bound_nodes}")

if __name__ == "__main__":
    analyze()
