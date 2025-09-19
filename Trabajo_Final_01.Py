#Importamos las librerías 
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# 1. Cargar datos
df = pd.read_excel("propinas.xlsx")

# 2. Exploración inicial
print("Primeras filas:")
print(df.head())

print("\nDimensiones del dataset (filas, columnas):", df.shape)

print("\nValores nulos:")
print(df.isnull().sum())

# 3. Limpieza de datos (renombramos columna)
df.rename(columns={"Propina": "Propina_porcentaje"}, inplace=True)

# 4. Filtros y selección
cena = df[df["Momento"] == "Cena"]
print("\nPropinas en la cena:\n", cena)

print("\nServicio y Propina:\n", df[["Servicio", "Propina_porcentaje"]])

# 5. Crear columna nueva
df["Propina_total"] = df["Total_cuenta"] * (df["Propina_porcentaje"] / 100)
print("\nNueva columna Propina_total:\n", df.head())

# 6. Estadísticas descriptivas
print("\nPromedio de propina:", df["Propina_total"].mean())
print("Maximo de propina:", df["Propina_total"].max())
print("Minimo de propina:", df["Propina_total"].min())
print("Desviacion estandar:", df["Propina_total"].std())

# 7. Visualizaciones
# Gráfico de barras (agrupado por servicio)
plt.figure(figsize=(8,5))
df.groupby("Servicio")["Propina_total"].sum().plot(kind="bar", color="green")
plt.title("Total de Propinas por Tipo de Servicio")
plt.ylabel("Total de Propinas")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.show()

# Histograma: distribución de propinas
plt.figure(figsize=(8,5))
plt.hist(df["Propina_total"], bins=10, color="lightgreen", edgecolor="black")
plt.title("Distribucion de Propinas Totales")
plt.xlabel("Propina Total")
plt.ylabel("Frecuencia")
plt.show()

# Gráfico tipo pie: Distribución de propinas por momento del día
plt.figure(figsize=(6,6))
df.groupby("Momento")["Propina_total"].sum().plot(kind="pie", autopct="%1.1f%%", cmap="Set3")
plt.title("Distribucion de Propinas por Momento del Día")
plt.ylabel("")

plt.show()
