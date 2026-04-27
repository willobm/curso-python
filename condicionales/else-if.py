ingreso_mensual = 11000
gasto_mensual = 11000

#IF anidado  y else if(elif)

if ingreso_mensual > 10000:
    if ingreso_mensual - gasto_mensual < 0: 
        print("Estas en deficit")
    elif ingreso_mensual - gasto_mensual > 3000:
        print("Ahora si estas bien")
    else:
        print("Estas gastando mucho, ojala te alcance")
    
elif ingreso_mensual > 1000:
    print("Estas bien en latinoamerica")
    
elif ingreso_mensual > 500:
    print("Estas bien en Argentina")
    
elif ingreso_mensual > 200:
    print("Esta bien en Venezuela")
    
else:
    print("Sos pobre")
