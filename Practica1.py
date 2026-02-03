import csv
import pandas as pd

# Definir una función leer_parque(nombre_archivo, parque) que abra el
# archivo indicado y devuelva una lista de diccionarios con la información del
# parque especificado. La lista debe tener un diccionario por cada árbol del parque
# elegido. Dicho diccionario debe tener los datos correspondientes a un árbol
# (recordar que cada fila del csv corresponde a un árbol).

# def leer_parque(nombre_archivo, parque):
#     with open(nombre_archivo,'rt') as file:
        
def leer_parque(nombre_archivo,parque):
    res = []
    df = pd.read_csv(nombre_archivo)
    dfp = df[df['espacio_ve'] == parque]
    columnas = dfp.columns.tolist() #puedo usar .tolist()?
    for i,fila in dfp.iterrows():
        inf = {}
        for columna in columnas:
            inf[columna] = fila[columna]
        res.append(inf)
    return res

resGP = leer_parque('/home/catherine/Downloads/ldd/arbolado-en-espacios-verdes.csv','GENERAL PAZ')
resLA = leer_parque('/home/catherine/Downloads/ldd/arbolado-en-espacios-verdes.csv','ANDES, LOS')
resC = leer_parque('/home/catherine/Downloads/ldd/arbolado-en-espacios-verdes.csv','CENTENARIO')
        

# Escribir una función especies(lista_arboles) que tome una lista de árboles
# como la generada en el ejercicio anterior y devuelva el conjunto de especies (la
# columna 'nombre_com' del archivo) que figuran en la lista.

def especies(lista_arboles):
    df = pd.DataFrame(data = lista_arboles)
    return set(df['nombre_com'])


res2 = especies(resGP)

# Escribir una función contar_ejemplares(lista_arboles) que, dada una
# lista como la generada con leer_parque(...), devuelva un diccionario en el
# que las especies sean las claves y tengan como valores asociados la cantidad de
# ejemplares en esa especie en la lista dada.
# Debería verse que en el parque General Paz hay 20 Jacarandás, en el Parque Los
# Andes hay 3 Tilos y en Parque Centenario hay 1 Laurel.


def contar_ejemplares(lista_arboles):
    df = pd.DataFrame(lista_arboles)
    return df['nombre_com'].value_counts().to_dict() #puedo usar esto?

res3 = contar_ejemplares(resGP)



# Escribir una función obtener_alturas(lista_arboles, especie) que,
# dada una lista como la generada con leer_parque(...) y una especie de
# árbol (un valor de la columna 'nombre_com' del archivo), devuelva una lista con
# las alturas (columna 'altura_tot') de los ejemplares de esa especie en la lista.
# Observación: Conviene devolver las alturas como números (de punto flotante) y
# no como cadenas de caracteres. Sugerimos hacer esto modificando
# leer_parque(...) o modificando el tipo del valor antes de utilizarlo.

def obtener_alturas(lista_arboles, especie): #no entiendo la observacion, la altura_tot esta en int
    df = pd.DataFrame(lista_arboles)
    dfe = df[df['nombre_com'] == especie]
    return dfe['altura_tot'].tolist()




# Usar la función para calcular la altura promedio y altura máxima de los
# 'Jacarandá' en los tres parques mencionados.

r1 = (obtener_alturas(resGP, 'Jacarandá'))
r2 = (obtener_alturas(resLA, 'Jacarandá'))
r3 = (obtener_alturas(resC, 'Jacarandá'))

dic = {'medida' : ['max','prom'], 'General Paz':[max(r1),(sum(r1))/len(r1)], 'Los Andes':[max(r2), (sum(r2))/len(r2)],'Centenario':[max(r3), (sum(r3))/len(r3)]}
res4 = pd.DataFrame(data = dic)
res4.set_index('medida',inplace = True)


# Escribir una función obtener_inclinaciones(lista_arboles, especie)
# que, dada una lista como la generada con leer_parque(...) y una especie
# de árbol, devuelva una lista con las inclinaciones (columna 'inclinacio') de
# los ejemplares de esa especie.

def obtener_inclinaciones(lista_arboles, especie):
    df = pd.DataFrame(lista_arboles)
    dfe = df[df['nombre_com'] == especie]
    return dfe['inclinacio'].tolist()

res5 = obtener_inclinaciones(resC,'Ciprés' )


# Combinando la función especies() con obtener_inclinaciones() escribir
# una función especimen_mas_inclinado(lista_arboles) que, dada una
# lista de árboles devuelva la especie que tiene el ejemplar más inclinado y su
# inclinación.

def especimen_mas_inclinado(lista_arboles):
    espec = especies(lista_arboles)
    max_inclinacion = -1
    res : str
    for especie in espec:
        max_espec = max(obtener_inclinaciones(lista_arboles, especie))
        if max_espec > max_inclinacion:
            max_inclinacion = max_espec
            res = especie
    return res,max_inclinacion

res6 = especimen_mas_inclinado(resLA)
    

# Volver a combinar las funciones anteriores para escribir la función
# especie_promedio_mas_inclinada(lista_arboles) que, dada una lista
# de árboles devuelva la especie que en promedio tiene la mayor inclinación y el
# promedio calculado.
# Resultados. Debería obtenerse, por ejemplo, que los Álamos Plateados del
# Parque Los Andes tiene un promedio de inclinación de 25 grados.
    
    
def especie_promedio_mas_inclinada(lista_arboles):
    espec = especies(lista_arboles)
    promedio_max = - 1
    res : str
    for especie in espec:
        inclinaciones = obtener_inclinaciones(lista_arboles, especie)
        promedio_espec = sum(inclinaciones)/len(inclinaciones)
        if promedio_espec > promedio_max:
            promedio_max = promedio_espec
            res = especie
    return res,promedio_max

res7 = especie_promedio_mas_inclinada(resLA)
    
    
    
    
    
    
    
    
    
    
    
    
    





