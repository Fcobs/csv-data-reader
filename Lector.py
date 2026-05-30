import pandas as pd

df = pd.read_csv('DatosCSV.csv',encoding= 'latin-1')

for row,datos in df.iterrows():
        nombre = datos['Nombre']
        edad = datos['Edad']
        estatura = datos['Estatura']
        nacionalidad = datos['Nacionalidad']
        
        print(f"Hola, mi nombre es {nombre},tengo {edad} años, mido {estatura} cm y soy de {nacionalidad}")