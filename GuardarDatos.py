import os
import numpy as np
import pandas as pd

# Crear la señal
t = np.linspace(0, 40, 4000)
u = np.piecewise(t, 
                 [t < 5, (t >= 5) & (t < 15), (t >= 15) & (t < 25), t >= 25],
                 [lambda t: 0,
                  lambda t: 0.3*t + 2,
                  lambda t: 5 + 2*np.sin(2*np.pi*0.5*t),
                  lambda t: 10 - 0.4*(t-25)])  

# Obtener el directorio donde está este script
script_dir = os.path.dirname(os.path.abspath(__file__))
csv_path = os.path.join(script_dir, 'senal.csv')

# Guardar el archivo CSV
df = pd.DataFrame({'tiempo': t, 'voltaje': u})
df.to_csv(csv_path, index=False)

print(f"✅ Archivo 'senal.csv' generado en: {csv_path}")
