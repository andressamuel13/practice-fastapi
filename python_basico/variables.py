print("hola mundo") #de esta manera imprimimos en consola

nombre = "Juan"  #esta es una cadena de texto o string
edad = 30  #esta es una variable de tipo entero o integer
print(f"Mi nombre es {nombre} y tengo {edad} años")  #de esta manera podemos concatenar variables dentro de un string
print("Mi nombre es " + nombre + " y tengo " + str(edad) + " años") #esta es otra forma de concatenar variables dentro de un string, pero es menos eficiente que la anterior

# Ejemplo de variable de tipo flotante
celcius = 36.5  #esta es una variable de tipo flotante o float
Fahrenheit = (celcius * 1.8) + 32 
print(f"{celcius} grados celcius son {Fahrenheit} grados Fahrenheit")

# Ejemplo de variable de tipo booleano
es_mayor_de_edad = False  #esta es una variable de tipo booleano o boolean
print(f"Es mayor de edad: {es_mayor_de_edad}")

