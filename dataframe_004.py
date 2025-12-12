import pandas as pd

#Reutilizamos el DataFrame del ejemplo anterior
data = {
    'Comercial': ['Ana','Ana','Ana', 'Luis','Luis', 'Luis','Marta','Marta', 'Marta'],
    'Mes': ["Enero", "Febrero", "Marzo", "Enero", "Febrero", "Marzo", "Enero", "Febrero", "Marzo"],
    'Importe': [1000, 1200, 1100, 900, 950, 1000, 1300, 1250, 1400]
}  
df = pd.DataFrame(data)

# Agrupamos por 'Comercial' y calculamos la suma de 'Importe'
totales = df.groupby('Comercial')['Importe'].sum().reset_index()
#totales.rename(columns={'Importe': 'Importe_Total'}, inplace=True)
# Podemos renombrar la columna para mayor claridad
print("\nTotales por comercial:\n")
print(totales)
# Unimos el DataFrame original con los totales

#Agrupamos por mes y calculamos la media de 'Importe'
media_mes = df.groupby('Mes')['Importe'].mean().round(2).reset_index()
#Redondeamos a 2 decimales con .round(2)
#Renombro la columna para mayor claridad
media_mes.rename(columns={'Importe': 'Promedio_Importe'}, inplace=True)
print("\nPromedio por mes:\n")
print(media_mes)

#Múltiples agregaciones: sum, mean, count, std
resumen = df.groupby('Comercial')['Importe'].agg(['sum', 'mean', 'count', 'std']).reset_index()
#std: desviación estándar de los importes 
#Renombro las columnas para mayor claridad
resumen.rename(columns={'sum': 'Total_Importe', 'mean': 'Promedio_Importe', 'count': 'Cantidad_Registros'},
                        inplace=True)
print("\nResumen estadístico por comercial:\n")
print(resumen)
