from pathlib import Path
import csv
import json
import os
from datetime import datetime


ruta = Path("C:\\Users\\Usuario\\Desktop\\UCALP - materias 2do\\lenguajes\\Nueva carpeta\\clase4.py\\actividad_2.csv")
"""
#1 Leer el archivo
#2 Identificar el día de la semana de cada entrenamiento.
with ruta.open("r", encoding="utf-8") as data:
    contenido = csv.DictReader(data) #transforma las fila del contenido en diccionarios separados por nombre de la primer linea timestamp = ,campeon = ,actividad = ,entrenador =
    for fila in contenido:
        entrenamiento = fila["actividad"]
        if entrenamiento not in["análisis de estrategia", "descanso"]: #entrenamiento no tiene que ser ni analisis.. ni descanso, si ninguno es salta TRUE
            fecha_fila = fila["timestamp"] #me traigo los datos que hay en la llave "timestamp"
            try: #El try y el except van, es por la dudas por si falta algun dato en cierta linea y me tire el value en lugar de parar el programa.
                fecha = datetime.strptime(fecha_fila, "%Y-%m-%d %H:%M")
                print(f"dia de la semana: {fecha.strftime("%A")}, entrenamiento: {entrenamiento}") #con este metodo y %A trae el dia que cae esa fecha
            except ValueError: #Si salta este tipo de error aparece en pantalla.
                print("Error de ValueError.")
"""

"""
#3. Indicar cuál es el/los día/s de la semana que tienen más sesiones de entrenamiento
diasEntrenamiento = {} #Uso diccionario para guardar los dias.
with ruta.open("r", encoding="utf-8") as data:
    contenido = csv.DictReader(data) #transforma las fila del contenido en diccionarios separados por nombre de la primer linea timestamp = ,campeon = ,actividad = ,entrenador =
    for fila in contenido:
        entrenamiento = fila["actividad"]
        if entrenamiento not in["análisis de estrategia", "descanso"]: #entrenamiento no tiene que ser ni analisis.. ni descanso, si ninguno es salta TRUE
            fecha_fila = fila["timestamp"].strip() #me traigo los datos que hay en la llave "timestamp"
            try: #El try y el except van, es por la dudas por si falta algun dato en cierta linea y me tire el value en lugar de parar el programa.
                fecha = datetime.strptime(fecha_fila, "%Y-%m-%d %H:%M")
                dia = fecha.strftime("%A") #con este metodo y %A trae el dia que cae esa fecha
                if dia not in diasEntrenamiento: #Si no esta guardado por ej el Sunday, lo guardo.
                    diasEntrenamiento[dia] = 1   #Guardo el dia si no esta en el diccionario.
                else:
                    diasEntrenamiento[dia] += 1  #Si el dia ya esta guardado, sumo en 1 la cantidad de ese dia.
            except ValueError: #Si salta este tipo de error aparece en pantalla.
                print("Error de ValueError.")
         
print(diasEntrenamiento)
"""
"""
#4 Cuántos días pasaron entre el primer y último entrenamiento.
primera_fecha = None
ultima_fecha = None
with ruta.open("r", encoding="utf-8") as data:
    contenido = csv.DictReader(data) #transforma las fila del contenido en diccionarios separados por nombre de la primer linea timestamp = ,campeon = ,actividad = ,entrenador =
    for fila in contenido:
        entrenamiento = fila["actividad"]
        if entrenamiento not in["análisis de estrategia", "descanso"]: #entrenamiento no tiene que ser ni analisis.. ni descanso, si ninguno es salta TRUE
            fecha_fila = fila["timestamp"].strip() #me traigo los datos que hay en la llave "timestamp"
            try: #El try y el except van, es por la dudas por si falta algun dato en cierta linea y me tire el value en lugar de parar el programa.
                fecha = datetime.strptime(fecha_fila, "%Y-%m-%d %H:%M")
                if primera_fecha is None:
                    primera_fecha = fecha
                ultima_fecha = fecha

            except ValueError: #Si salta este tipo de error aparece en pantalla.
                print("Error de ValueError.")


if primera_fecha and ultima_fecha:
    diferencia = abs(primera_fecha - ultima_fecha)
print(f"Hay {diferencia} dias de diferencia entre el primer y ultimo día de entrenamiento.")
"""
"""
#5. Mostrar el campeón que más entrenó.
campeonesTrainig = {}
with ruta.open("r", encoding="utf-8") as data:
    contenido = csv.DictReader(data) #transforma las fila del contenido en diccionarios separados por nombre de la primer linea timestamp = ,campeon = ,actividad = ,entrenador =
    for fila in contenido:
        entrenamiento = fila["actividad"]
        if entrenamiento not in["análisis de estrategia", "descanso"]: #entrenamiento no tiene que ser ni analisis.. ni descanso, si ninguno es salta TRUE
            campeon_fila = fila["campeon"] #me traigo los datos que hay en la llave "timestamp"
            try: #El try y el except van, es por la dudas por si falta algun dato en cierta linea y me tire el value en lugar de parar el programa.
                if campeon_fila not in campeonesTrainig:
                    campeonesTrainig[campeon_fila] = 1
                else:
                    campeonesTrainig[campeon_fila] += 1
               
            except ValueError: #Si salta este tipo de error aparece en pantalla.
                print("Error de ValueError.")


campeonMaxList = [] #Hago esta lista para sacar la cantidad de campeones con el record. Si es 1 solo o varios.
campeonMax = max(campeonesTrainig.values()) #campeonMax es el campeón que más veces entreno. Pero no devuelve el nombre, solo cuanto entreno.
for campeon in campeonesTrainig:
    if campeonesTrainig[campeon] == campeonMax:
        campeonMaxList.append(campeon) #campeon me devuelve el nombre
        
print(f"El campeón que más veces entrenó es: {campeonMax} y es/son {campeonMaxList}.")
"""
"""
#6 Promedio de entrenamientos por cada día de la semana.
diasSemanaTotales = {}
entrenamientoPorDia = {}
fechaAct = None

with ruta.open ("r", encoding="utf-8") as data:
    contenido = csv.DictReader(data)
    for fila in contenido:
        fecha_fila_totales = fila["timestamp"].strip() # <----- a partir de acá contador de cuantas veces aparece cada día.
        try:
            fecha_totales = datetime.strptime(fecha_fila_totales, "%Y-%m-%d %H:%M")
            dias_totales = fecha_totales.strftime("%A")
            fecha_sola = fecha_totales.date()  # solo la parte de la fecha
            if fecha_sola != fechaAct:
                if dias_totales not in diasSemanaTotales:
                    diasSemanaTotales[dias_totales] = 1
                    fechaAct = fecha_sola
                else:
                    diasSemanaTotales[dias_totales] += 1
                    fechaAct = fecha_sola
        except ValueError:
            print("Error de ValueError")

        entrenamiento = fila["actividad"] # <----- a partir de acá contador de cuantos veces se entreno por dia.
        if entrenamiento not in ["descando", "análisis de estrategia"]:
            fecha_fila = fila["timestamp"].strip()
            try:
                fecha = datetime.strptime(fecha_fila, "%Y-%m-%d %H:%M")
                dia = fecha.strftime("%A")
                if dia not in entrenamientoPorDia:
                    entrenamientoPorDia[dia] = 1
                else:
                    entrenamientoPorDia[dia] += 1
            except ValueError:
                print("Error de ValueError")

for dia in entrenamientoPorDia:
    cantEntrenamientoDia = entrenamientoPorDia[dia]
    if dia in diasSemanaTotales:
        cantVecesEseDia = diasSemanaTotales[dia]
        prom = cantEntrenamientoDia / cantVecesEseDia
        print(f"El día {dia} el promedio de entrenamientos por cada día de la semana es de {prom:.1f} veces.")
"""
"""
#7 Campeón que más entrena los fines de semana (sábado y domingo).
finDeSemanaCampeonesCont = {}
with ruta.open("r", encoding="utf-8") as data:
    contenido = csv.DictReader(data)
    for fila in contenido:
        entrenamiento = fila["actividad"]
        if entrenamiento not in ["descanso", "análisis de estrategia"]:
            fecha_fila = fila["timestamp"].strip()
            try:
                fecha = datetime.strptime(fecha_fila, "%Y-%m-%d %H:%M")
                dia = fecha.strftime("%A").lower().strip()

                campeon = fila["campeon"]
                if dia in ["sunday", "saturday"]:
                    if campeon not in finDeSemanaCampeonesCont:
                        finDeSemanaCampeonesCont[campeon] = 1
                    else:
                        finDeSemanaCampeonesCont[campeon] += 1
                
            except ValueError:
                print("Error en ValueError")

campeonesMasEntrenan = []
maxEntrenamientoCampeon = max(finDeSemanaCampeonesCont.values())

for campeon in finDeSemanaCampeonesCont:
    cantPorCampeon = finDeSemanaCampeonesCont[campeon]
    if cantPorCampeon == maxEntrenamientoCampeon:
        campeonesMasEntrenan.append(campeon)

print(campeonesMasEntrenan) #Devuelve lo que más entrenaron el fin de semana.
"""
"""
#8 En una carpeta llamada salida, que se debe generar, crear un archivo .csv que para cada campeón muestre la cantidad de entrenamientos (indicar campeón y cantidad)

campeonesTrainig = {}
with ruta.open("r", encoding="utf-8") as data:
    contenido = csv.DictReader(data) #transforma las fila del contenido en diccionarios separados por nombre de la primer linea timestamp = ,campeon = ,actividad = ,entrenador =
    for fila in contenido:
        entrenamiento = fila["actividad"]
        if entrenamiento not in["análisis de estrategia", "descanso"]: #entrenamiento no tiene que ser ni analisis.. ni descanso, si ninguno es salta TRUE
            campeon_fila = fila["campeon"] #me traigo los datos que hay en la llave "timestamp"
            try: #El try y el except van, es por la dudas por si falta algun dato en cierta linea y me tire el value en lugar de parar el programa.
                if campeon_fila not in campeonesTrainig:
                    campeonesTrainig[campeon_fila] = 1
                else:
                    campeonesTrainig[campeon_fila] += 1
               
            except ValueError: #Si salta este tipo de error aparece en pantalla.
                print("Error de ValueError.")

ruta2 = Path("C:\\Users\\Usuario\\Desktop\\UCALP - materias 2do\\lenguajes\\Nueva carpeta\\clase4.py\\salida\\cantidad_entrenamientos.csv")
with ruta2.open("w", encoding="utf-8") as pegar:
    contenidoPegar = csv.writer(pegar)
    contenidoPegar.writerow(["campeon", "cantidad_entrenamientos"])
    for campeon, cantidad in campeonesTrainig.items(): #"el campeon, cantidad in campeonesTrainig.items()" eso sirve con el diccionario, sacas ambos datos digamos de cada fila
        contenidoPegar.writerow([campeon, cantidad]) #Los datos sacados los pegas en el archivo .csv
print(contenidoPegar)
"""
"""
#9 Generar un archivo .json en la misma carpeta (salida) que indique el total de registros y para cada día, los campeones que entrenaron, junto con cuántas veces entrenó cada uno.

archivo_csv = Path("C:\\Users\\Usuario\\Desktop\\UCALP - materias 2do\\lenguajes\\Nueva carpeta\\clase4.py\\salida\\cantidad_entrenamientos.csv")
archivo_json = Path("C:\\Users\\Usuario\\Desktop\\UCALP - materias 2do\\lenguajes\\Nueva carpeta\\clase4.py\\salida\\resumen_entrenamientos.json")

# Diccionario para acumular los datos
entrenamientos = {}
total_registros = 0


with archivo_csv.open("r", encoding="utf-8") as data:
    contenido = csv.DictReader(data)
    for fila in contenido:
        campeon = fila.get("campeon")
        cantidad = fila.get("cantidad_entrenamientos")
        if campeon and cantidad:
            cantidad = int(cantidad)  # convertir a número
            entrenamientos[campeon] = cantidad
            total_registros += cantidad


salida_json = { #Estructura para el JSON
    "total_registros": total_registros,
    "campeones": [
        {"nombre": c, "veces": v} for c, v in entrenamientos.items()
    ]
}


with archivo_json.open("w", encoding="utf-8") as f: # Guardamos el JSON en la misma carpeta
    json.dump(salida_json, f, ensure_ascii=False, indent=4)

print("Archivo JSON se generado correctamente en la carpeta 'salida'.")
"""