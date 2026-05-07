cadena1 = "55555"
cadena2 = "Vivo en ecuador y en quito"
# todo en mayusculas
resultado1 = cadena1.upper()
# todo en minusculas
resultado2 = cadena2.lower()
# Primera letra en mayusculas
resultado3 = cadena2.capitalize()
# Buscamos una cadena en otra cadena, devuele la posición, si no encuentra nada retorna -1
resultado4 = cadena1.find("W")
# Buscamos una cadena en otra cadena, devuele la posición, si no encuentra nada retorna un excepcion
#resultado5 = cadena1.index("w")

#Si es numerico, devolvemos True, sino False
es_numerico = cadena1.isnumeric()

#Si es alfanumerico devolvemos True, sino False
# un alfa numerico son las letras de la a-z espacios u otros simbolos no lo son
es_alfa_numerico = cadena2.isalpha()

# Contamos las coincidencias de una cadena dentro de otra cadena
cuantas_veces = cadena2.count('en')

# Contamos la cantidad de caracteres
cantidad_char = cadena2.__len__()
cantidad_char2 = len(cadena2)

#Verificaos si una cadena empieza con una cadena determinada

empieza_con = cadena2.startswith("V")

#Verificamos si una cadna finaliza con una cadena determinada

finaliza_con = cadena1.endswith("y")

print(resultado1)
print(resultado2)
print(resultado3)
print(resultado4)
#print(resultado5)
print(es_numerico)
print(es_alfa_numerico)
print(cuantas_veces)
print(cantidad_char)
print(cantidad_char2)
print(empieza_con)
print(finaliza_con)