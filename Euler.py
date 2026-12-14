import math
import numpy as np

def euler_non_autonome(a, b, f, y0, h = 0, n = 0):
    if n == 0 and h != 0:
        n = math.ceil((b - a) / h)
    elif n != 0 and h == 0:
        h = (b - a) / n
    else:
        return None
    T = np.linspace(a, b, int(n + 1))
    Z = np.zeros(n + 1)
    Z[0] = y0
    for i in range(n):
        Z[i + 1] = Z[i] + h * f(T[i], Z[i])
    return T, Z

def euler_autonome(a, b, f, y0, h = 0, n = 0):
    if n == 0 and h != 0:
        n = math.ceil((b - a) / h)
    elif n != 0 and h == 0:
        h = (b - a) / n
    else:
        return None
    T = np.linspace(a, b, int(n + 1))
    Z = np.zeros(n + 1)
    Z[0] = y0
    for i in range(n):
        Z[i + 1] = Z[i] + h * f(Z[i])
    return T, Z