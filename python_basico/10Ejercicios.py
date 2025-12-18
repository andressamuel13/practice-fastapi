# 1 Pedir el nombre y saludar al usuario
# nombre_usuario = input("como te llamas?")
# print(f"Hola, {nombre_usuario}!")

# 2 Sumar dos números
# numero1 = int(input("ingrese el numero 1: "))
# numero2 = int(input("ingrese el numero 2: "))
# suma = numero1 + numero2
# print(f"La suma de {numero1} y {numero2} es {suma}")

# 3 Convertir grados Celsius a Fahrenheit
# celcius = float(input("Ingrese la temperatura en grados Celsius: ")) 
# Fahrenheit = (celcius * 1.8) + 32 
# print(f"{celcius} grados celcius son {Fahrenheit} grados Fahrenheit")

# 4 Calcular el área de un rectángulo
# base = int(input("ingrese la base del rectangulo: "))
# altura = int(input("ingrese la altura del rectangulo: "))
# area = (base * altura) / 2 

# if base < 0 or altura < 0:
#     print("no se permite valores negativos")
# else:
#     print(f"El area del rectangulo es {area}")

# 5 Verificar si un número es par o impar
# numero = int(input("ingrese el numero: "))

# if numero % 2 == 0:
#     print(f"El numero {numero} es par")
# else:
#     print(f"El numero {numero} es impar")

# 6 Calcular el promedio de tres números
# num1 = float(input("Ingrese el primer número: "))
# num2 = float(input("Ingrese el segundo número: "))
# num3 = float(input("Ingrese el tercer número: "))

# promedio = (num1 + num2 + num3) / 3
# print(f"El promedio de {num1}, {num2} y {num3} es {promedio}")

# 7 potencia elevar un número a otro
# base = 20 
# exponente = 10 
# potencia = base ** exponente
# print(f"{base} elevado a la {exponente} es igual a {potencia}")

# 8 Convertir metros a centímetros
# metros = int(input("ingrese los metros: "))
# centimetros = int(input("ingrese los centimetros: "))

# convercion = metros * (centimetros/1.0) 
# print(f"la conversion es {convercion}")

# 9 Calcular el perímetro de un cuadrado
# p1 = int(input("ingrese el perimetro 1: "))
# p2 = int(input("ingrese el perimetro 2: "))
# p3 = int(input("ingrese el perimetro 3: "))
# p4 = int(input("ingrese el perimetro 4: "))
# perimetro = p1 + p2 + p3 + p4

# if p1 < 0 or p2 < 0 or p3 < 0 or p4 < 0:
#     print("no se puede permitir valores negativos")
# else:
#     print(f"el resultado de los perimtros es: {perimetro}")

# 10 verificar si un numero es positivo negativo o 0 
# numero = int(input("ingrese el numero: "))

# if numero < 0:
#     print(f"el numero es: {numero} es negativo")
# elif numero > 0:
#     print(f"el numero es: {numero} es positivo")
# elif type(numero) != int:
#     print("el numero debe de ser un entero")
# else:
#     print(f"el numero es: {numero} es 0")

try:
    numero = int(input("Ingrese un número entero: "))

    if numero < 0:
        print(f"El número {numero} es negativo")
    elif numero > 0:
        print(f"El número {numero} es positivo")
    else:
        print("El número es 0")

except ValueError:
    print("Error: Debe ingresar un número ENTERO válido.")
