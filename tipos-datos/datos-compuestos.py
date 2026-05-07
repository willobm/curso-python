# Lista de datos (Se puede modificar)

lista = ["Wilson",45,True]
lista[2] = False
print(lista)
print(lista[1])

#La tupla (no se puede mdificar)
tupla = ("Wilson",45,True)
#La siguiente linea no es permitido
#tupla[2] = False
print (tupla[2])

# Creado un conjunto (set)
conjunto = {"Wilson",45,True}
# no se puede modificar
#conjunto[2] = 36

#Pero si se puede redefinir
conjunto = {"German",25,False}
print(conjunto)
#tampoco me permite acceder al indice
#print(conjunto[1])
#tampoco puede haber datos repetidos
#La siguiente linea solo se vera una vez el dato "45"
conjunto = {"German",25,False,25}
print(conjunto)
#Creando un diccionario (dict), la estructura es key: value y separamos por comas "," 
diccionario = {
    'nombre': "Wilso German Flores",
    'alegre': True,
    'altura': 1.70,
    'dato_duplicado': 1.70
    
}
print(diccionario['nombre'])