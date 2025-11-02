import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp
from scipy.interpolate import interp1d

# --- Parámetros del circuito ---
# Caso1
#R = 100
#L = 0.1
#Cap = 1e-6 

# Caso 2
#R = 10
#L = 1
#Cap = 1e-3

# Caso 3
R = 2
L = 1
Cap = 1e-3

# --- Modelo en espacio de estados (corregido) ---
A = np.array([[0, 1/Cap],
              [-1/L, -R/L]])
B = np.array([[0],
              [1/L]])
C = np.array([[1, 0]])   # Voltaje en el capacitor
D = np.array([[0]])

# --- Cargar la señal desde el archivo CSV ---
# Asegúrate de que el archivo 'senal.csv' esté en la misma carpeta que este script
data = np.loadtxt('senal.csv', delimiter=',', skiprows=1)
t_csv = data[:, 0]
u_csv = data[:, 1]

# --- Crear un interpolador continuo para u(t) ---
# Esto permite que el solver use valores intermedios de la señal
u_interp = interp1d(t_csv, u_csv, kind='linear', fill_value="extrapolate")

# --- Definir el modelo dinámico ---
def modelRLC(t, x):
    u = float(u_interp(t))           # valor continuo de la entrada
    dxdt = A @ x.reshape(-1, 1) + B * u
    return dxdt.flatten()

# --- Tiempo de simulación (igual al de la señal) ---
t_eval = np.linspace(t_csv[0], t_csv[-1], len(t_csv))

# --- Resolver con solve_ivp (≈ ode45) ---
sol = solve_ivp(modelRLC, [t_eval[0], t_eval[-1]], [0, 0],
                t_eval=t_eval, method='RK45', rtol=1e-6, atol=1e-9)

# --- Calcular la salida ---
X = sol.y
y_out = (C @ X + D * u_csv[:len(t_eval)]).flatten()

# --- Graficar ---
plt.figure(figsize=(10, 7))

plt.subplot(2, 1, 1)
plt.plot(t_csv, u_csv, 'r', linewidth=1.3)
plt.title('Entrada $u(t)$ desde archivo CSV')
plt.ylabel('Voltaje de entrada [V]')
plt.grid(True)

plt.subplot(2, 1, 2)
plt.plot(t_eval, y_out, 'b', linewidth=1.3)
plt.title('Respuesta del sistema RLC (solve_ivp ≈ ode45)')
plt.xlabel('Tiempo [s]')
plt.ylabel('$V_C$ [V]')
plt.grid(True)

plt.tight_layout()
plt.show()
