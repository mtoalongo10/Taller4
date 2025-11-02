# ***********************************************************************
# ******** Respuesta al escalón e impulso del circuito RLC **************
# ********************* Usando control.step_response ********************
# ***********************************************************************

import numpy as np
import matplotlib.pyplot as plt
from control import ss, step_response, impulse_response
from scipy.integrate import solve_ivp

# Parámetros del circuito
R = 100      # Ohmios
L = 0.1      # Henrios
Cap = 1e-6   # Faradios

# Matrices del espacio de estados
A = np.array([[0, 1],
              [-1/(L*Cap), -R/L]])
B = np.array([[0],
              [1/L]])
C = np.array([[1/Cap, 0]])
D = np.array([[0]])

# Definir el sistema
sys = ss(A, B, C, D)

# --- Respuesta al escalón ---
t1, y_step = step_response(sys)
plt.figure(figsize=(6, 6))
plt.subplot(2, 1, 1)
plt.plot(t1, y_step.T, linewidth=1.3)
plt.xlabel('Time [s]')
plt.ylabel('Vc [V]')
plt.title('Respuesta al Escalón')
plt.grid(True)

# --- Respuesta al impulso ---
t2, y_impulse = impulse_response(sys)
plt.subplot(2, 1, 2)
plt.plot(t2, y_impulse.T, linewidth=1.3)
plt.xlabel('Time [s]')
plt.ylabel('Vc [V]')
plt.title('Respuesta al Impulso')
plt.grid(True)
plt.tight_layout()
plt.show()


# ***********************************************************************
# ************ Respuesta al escalón del circuito RLC ********************
# ************************ Usando solve_ivp *****************************
# ***********************************************************************

def modelRLC(t, x, A, B, u):
    return (A @ x + B.flatten() * u)

ts = 0.015   # Tiempo de simulación
tspan = [0, ts]
u = 1        # Voltaje de entrada
x0 = [0, 0]  # Condiciones iniciales

sol = solve_ivp(lambda t, x: modelRLC(t, x, A, B, u), tspan, x0, dense_output=True)
t = np.linspace(0, ts, 200)
X = sol.sol(t)
y = C @ X + D * u

plt.figure()
plt.plot(t, y.T, linewidth=1.3)
plt.xlabel('Time [s]')
plt.ylabel('Vc [V]')
plt.title('Respuesta del sistema al escalon')
plt.grid(True)
plt.show()


# ***********************************************************************
# *********** Respuesta del sistema a una señal arbitraria **************
# ************************ Usando solve_ivp *****************************
# ***********************************************************************

fs = 100000
tspan = np.arange(0, 0.05, 1/fs)
N = len(tspan)

# Señal de entrada u(t)
u = np.zeros_like(tspan)
u[(tspan >= 0.015) & (tspan < 0.03)] = 5
u[tspan >= 0.03] = 10

# Inicialización
X = np.zeros((2, N))
t = np.zeros(N)
X[:, 0] = [0, 0]

for k in range(1, N):
    sol = solve_ivp(lambda t, x: modelRLC(t, x, A, B, u[k-1]),
                    [tspan[k-1], tspan[k]], X[:, k-1])
    t[k] = sol.t[-1]
    X[:, k] = sol.y[:, -1]

y = (C @ X + D * u).flatten()

plt.figure()
plt.plot(t, y, linewidth=1.3)
plt.xlabel('Time [s]')
plt.ylabel('Vc [V]')
plt.title('Respuesta del sistema a señal arbitraria 1')
plt.grid(True)
plt.show()