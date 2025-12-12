import pandas as pd

#Reutilizamos el DataFrame del ejemplo anterior
data = {
    'Comercial': ['Ana','Ana','Ana', 'Luis','Luis', 'Luis','Marta','Marta', 'Marta'],
    'Mes': ["Enero", "Febrero", "Marzo", "Enero", "Febrero", "Marzo", "Enero", "Febrero", "Marzo"],
    'Ventas': [1000, 1200, 1100, 900, 950, 1000, 1300, 1250, 1400]
}   
df = pd.DataFrame(data)

# Creamos un filtrado booleano para ventas mayores a 1100, devolviendo
# un DataFrame con las filas que cumplen la condición   
print('Ventas mayores a 1100:')

# Filtramos las ventas mayores a 1100 con un filatrado booleano
print(df[df['Ventas'] > 1100])  
print("\n")

# Filtramos las ventas del comercial 'Ana'
print("Ventas del comercial Ana:")

# Filtramos las ventas del comercial Ana
# Usamos doble corchete para devolver un DataFrame en lugar de 
# una Serie con una comparativa booleana == 'Ana'
# encadenando la selección de columnas con [["Mes", "Ventas"]]
print(df[df['Comercial'] == 'Ana'][["Mes", "Ventas"]])
print("\n")


