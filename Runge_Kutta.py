import math
import numpy as np

def RK2_non_autonome(a, b, f, y0, h = 0, n = 0):
    if n == 0 and h != 0:
        n = math.ceil((b - a) / h)
    elif n != 0 and h == 0:
        h = (b - a) / n
    else:
        return None
    T = np.linspace(a, b, int(n + 1))
    Z = np.zeros(i + 1)
    Z[0] = y0
    for i in range(n):
        t = T[i] + h / 2
        z = Z[i] + (h / 2) * f(T[i], Z[i])
        Z[i + 1] = Z[i] + h * f(t, z)
    return T, Z

def RK2_autonome(a, b, f, y0, h = 0, n = 0):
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
        z = Z[i] + (h / 2) * f(Z[i])
        Z[i + 1] = Z[i] + h * f(z)
    return T, Z

def RK4_non_autonome(a, b, f, y0, h = 0, n = 0):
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
        k1 = f(T[i], Z[i])
        k2 = f(T[i] + h / 2, Z[i] + (h / 2) * k1)
        k3 = f(T[i] + h / 2, Z[i] + (h / 2) * k2)
        k4 = f(T[i + 1], Z[i] + h * k3)
        Z[i + 1] = Z[i] + (h / 6) * (k1 + 2 * k2 + 2 * k3 + k4)
    return T, Z

def RK4_autonome(a, b, f, y0, h = 0, n = 0):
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
        k1 = f(Z[i])
        k2 = f(Z[i] + (h / 2) * k1)
        k3 = f(Z[i] + (h / 2) * k2)
        k4 = f(Z[i] + h * k3)
        Z[i + 1] = Z[i] + (h / 6) * (k1 + 2 * k2 + 2 * k3 + k4)
    return T, Z