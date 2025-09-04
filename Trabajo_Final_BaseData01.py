#Importamos las librerías
import pandas as pd
import numpy as np

# Crear datos de ejemplo, no le vi necesario colocarle nombre de clientes 
data = {
    'Servicio': ['Mesa', 'Bar', 'Terraza', 'Mesa', 'Bar', 'Terraza', 'Mesa', 'Bar', 'Terraza', 'Mesa'],
    'Momento': ['Almuerzo', 'Almuerzo', 'Almuerzo', 'Cena', 'Cena', 'Cena', 'Cena', 'Almuerzo', 'Cena', 'Almuerzo'],
    'Total_cuenta': [45.50, 28.75, 35.20, 78.90, 22.40, 65.30, 92.10, 19.80, 55.60, 42.30],
    'Propina': [15, 10, 12, 18, 8, 15, 20, 10, 16, 12],
    'Cantidad': [1, 2, 1, 1, 3, 2, 1, 2, 1, 1]
}

# Crear DataFrame
df = pd.DataFrame(data)

# Guardar como CSV
df.to_csv('propinas.csv', index=False)

print("Archivo propinas.csv creado exitosamente!")
print("\nContenido del archivo:")
print(df)