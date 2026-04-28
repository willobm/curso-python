cadena1 = "Hola soy Wilson Flores"
cadena2 = "Vivo en ecuadorR"
# todo en mayusculas
resultado1 = cadena1.upper()
# todo en minusculas
resultado2 = cadena2.lower()
# Primera letra en mayusculas
resultado3 = cadena2.capitalize()
# Buscamos una cadena en otra cadena, devuele la posición, si no encuentra nada retorna -1
resultado4 = cadena1.find("W")
## Buscamos una cadena en otra cadena, devuele la posición, si no encuentra nada retorna un excepcion
resultado5 = cadena1.index("w")

print(resultado1)
print(resultado2)
print(resultado3)
print(resultado4)
print(resultado5)