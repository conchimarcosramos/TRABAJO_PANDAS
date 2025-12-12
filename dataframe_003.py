import pandas as pd

#Reutilizamos el DataFrame del ejemplo anterior
data = {
    'Comercial': ['Ana','Ana','Ana', 'Luis','Luis', 'Luis','Marta','Marta', 'Marta'],
    'Mes': ["Enero", "Febrero", "Marzo", "Enero", "Febrero", "Marzo", "Enero", "Febrero", "Marzo"],
    'Ventas': [1000, 1200, 1100, 900, 950, 1000, 1300, 1250, 1400]
}           
df = pd.DataFrame(data)

#Añadimos una nueva columna 'Comisión' con un cálculo basado en las ventas
df['Comisión'] = df['Ventas'] * 0.05  # 5% de comisión sobre las ventas 
print(df)
# Mostramos el DataFrame actualizado

#Eliminamos la columna 'Comisión'
#df = df.drop(columns=['Comisión'])
#print("\nDataFrame después de eliminar la columna 'Comisión':")
#print(df)

#Eliminamos la columna 'Comisión'
df.drop('Comisión', axis=1, inplace=True)
print("\nDataFrame después de eliminar la columna 'Comisión':")
print(df)

#inplace=True modifica el DataFrame original sin necesidad de reasignarlo.
#axis=1 indica que estamos eliminando una columna (axis=0 sería para filas).

df.rename(columns={'Ventas': 'Importe'}, inplace=True)
print("\nDataFrame después de renombrar la columna 'Ventas' a 'Importe':")
print(df)

