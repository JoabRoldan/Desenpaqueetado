datos = [1,2,3,4,5]

print(f"Areglo original : {datos}")


copia_datos =[*datos]


copia_datos = datos
print(f"Lista 2 : {datos}")
copia_datos.append(6) #se añade este dato a ambas listas


print(*datos)
print(f"Lista originaL id {id(datos)}, contenido: {datos}") #en una variable se copia la informacion tal cual
print(f"Lista 2 id {id(copia_datos)}, contenido: {copia_datos}") #se hace una copia de la referencia de memoria para ahorrar recurso

def impresion_nombres(*nombres):
    print(f"Los nombres son :", *nombres)
impresion_nombres("Joab","Alejandro","Alma")
    
    
def impresion_datos(**data):
    print(f"Los datos son : {data}")
impresion_datos(nombre="joab", tel=1244545,carrera="sistemas")
diccionario_datos = {"marca" : "DELL","modelo" : "adsde"}
coía_diccionario = {**diccionario_datos}
impresion_datos(**diccionarito_datos)
                                                                                                                                        