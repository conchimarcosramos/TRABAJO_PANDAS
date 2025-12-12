import pandas as pd

#cargamos datos de un archivo CSV
df = pd.read_csv('empleados.csv')
print("DataFrame cargado desde 'empleados.csv':\n")
print(df)

#rellenamos valores faltantes Nan con el valor 'Desconocido' en la columna 'Departamento'
df["Edad"].fillna(df["Edad"].mean(), inplace=True)
print("\nDataFrame después de rellenar valores faltantes en 'Edad':\n")
print(df)

#Eliminamos duplicados basándonos en la columna 'Nombre'
df.drop_duplicates(subset=['Nombre'], inplace=True)
print("\nDataFrame después de eliminar duplicados basándonos en 'Nombre':\n")
print(df)

#cambiamos el tipo de datos de Edad a entero
df['Edad'] = df['Edad'].astype(int)
print("\nDataFrame después de cambiar el tipo de datos de 'Edad' a entero:\n")
print(df)

#guardamos el DataFrame modificado a un nuevo archivo CSV
df.to_csv('empleados_modificado.csv', index=False)
print("\nDataFrame modificado guardado en 'empleados_modificado.csv'")  


