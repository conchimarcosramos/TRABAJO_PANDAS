import pandas as pd

# Creamos un DataFrame de ejemplo
# Datos de ventas mensuales por comercial, donde cada comercial tiene 
# varias entradas para diferentes meses
# Data serán las columnas de nuestro DataFrame

data = {
    'Comercial': ['Ana','Ana','Ana', 'Luis','Luis', 'Luis','Marta','Marta', 'Marta'],
    'Mes': ["Enero", "Febrero", "Marzo", "Enero", "Febrero", "Marzo", "Enero", "Febrero", "Marzo"],
    'Ventas': [1000, 1200, 1100, 900, 950, 1000, 1300, 1250, 1400]
}

# Creamos el DataFrame e importamos pandas
# con pd.Dataframe lo que hacemos es crear un DataFrame a partir de un 
# diccionario en tabla

df = pd.DataFrame(data)

# Mostramos las primeras filas del DataFrame(5 filas por defecto)
print("Primeras filas del DataFrame:")
print(df.head())
print("\n")

#Información general del DataFrame: tipos, memoria, nulos, etc.
print("Información general del DataFrame:")
print(df.info())
print("\n")

# Estadísticas descriptivas del DataFrame: media, std, min, max, percentiles
print("Estadísticas descriptivas del DataFrame:")
print(df.describe())
print("\n")
