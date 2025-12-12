import pandas as pd

#Cargamos datos de los dos archivos csv (ventas y objetivos)
ventas = pd.read_csv('ventas.csv')
objetivos = pd.read_csv('objetivos.csv')
print("DataFrame de Ventas:\n")
print(ventas)

#Unimos los DataFrames de ventas y objetivos 
df_merge = pd.merge(ventas, objetivos, on=['ID'], how='left')
print("\nDataFrame después de unir Ventas y Objetivos:\n")
print(df_merge) 

#Creamos una columna de Cumplimiento de Objetivos (%)
df_merge['Cumplimiento'] = (df_merge['Ventas'] / df_merge['Objetivo'] * 100).round(2)
print("\nDataFrame con columna de Cumplimiento de Objetivos (%):\n")
print(df_merge)

#Mostramos los tres mejores comerciales según el cumplimiento de objetivos
print ("\nTres mejores comerciales\n")
print(df_merge.nlargest(3, 'Cumplimiento'))

#Vendedores con objetivos , sin nan, informacion adicional  
print("\nVendedores con objetivos asignados:\n")
print(df_merge.dropna(subset=['Cumplimiento'])) 