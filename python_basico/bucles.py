# numero = 0 #inicio de variable
# for i in range(10): #aca se define el rango del bucle
#     numero += 1 #esto es igual a numero = numero + 1 se usa para ir incrementando el bucle para que no se vuelva innfinito
#     print(f"El número actual es: {numero}")

# numero = 0 # se define la variable y en cuanto se inicializa el bucle
# for i in range(1, 11, 2): # en este rango lo que hace es (inicio, fin, paso) (1-inicio 11-fin 2-paso)
#     print(i)

#recorreindo un array o lista con for
# numeros = [5, 10, 15, 20, 25] # definicion de una lista
# for numero in numeros: # aca lo que hacemos es inicalizar el bucle for con una nueva variable que se 
#     #llama numero que va a hacer el que va a tener la lista numeros la 
#     #traduccion del bucle seria para numero en numeros
#     print(f"El número actual es: {numero}")

# ejercicio 2
# numeros = 0
# for i in range(21):
#     if numeros % 2 == 0:
#         print(f"El número {numeros} es par")
#     else:
#         print(f"El número {numeros} es impar")
#     numeros += 1    

# ejercicio 3 
# numero = int(input("Ingrese el número: "))
# suma = 0

# for i in range(1, numero + 1):
#     suma += i

# print(f"La suma es: {suma}")

# ejercicio 4
# numero = int(input("ingrese el numero: "))
# for i in range(11):
#     resultado = numero * i
#     print(f"{numero} x {i} = {resultado}")

#ejercicio 5
# palabra = input("Ingrese la palabra: ")
# contador = 0

# for letra in palabra:
#     contador += 1

# print(f"La palabra tiene {contador} letras")


# def numeros ():
#     lista_numeros = [1,-2,3,4,5,6,7,8,9,0]
#     positivos = 0
#     negativos = 0
#     ceros = 0
#     for numero in lista_numeros:
#         if numero > 0:
#             positivos += 1
#         elif numero < 0:
#             negativos += 1
#         else:
#             ceros += 1
#     print(f"Positivos: {positivos}")
#     print(f"Negativos: {negativos}")
#     print(f"Ceros: {ceros}")
# numeros()

# def validador_contraseña():
#     contraseña = input("ingrese la contraseña: ")
#     for c in contraseña:
#         if len( contraseña) >= 8 and c.isdigit() and c.isalpha():
#             print("contaseña valida")
#         else:
#             print("contraseña invalida")
# validador_contraseña()

# def validador_contraseña():
#     contraseña = input("Ingrese la contraseña: ")

#     tiene_letra = False
#     tiene_numero = False

#     # Primero verificamos la longitud
#     if len(contraseña) < 8:
#         print("Contraseña inválida: menos de 8 caracteres")
#         return

#     # Recorremos la contraseña
#     for c in contraseña:
#         if c.isalpha():          # Si es letra
#             tiene_letra = True
#         elif c.isdigit():        # Si es número
#             tiene_numero = True

#     # Evaluamos los resultados
#     if tiene_letra and tiene_numero:
#         print("Contraseña válida")
#     else:
#         print("Contraseña inválida: debe contener letras y números")

# # Ejecutar
# validador_contraseña()


# def validador ():
#     password = input("ingrese la contraseña: ")
#     if len(password) >= 8:
#         print("contraseña valida")
#     else:
#         print("contraseña invalida")

#     letra = False
#     numero = False
#     for x in password:
#         if x.isdigit():
#             numero = True
#         elif x.isalpha():
#             letra = True

#     if letra and numero:
#         print("contraseña valida")
#     else:
#         print("contraseña invalida")
# validador()

# def notas():
#     lista_notas = [85, 92, 78, 90, 88]
#     suma = 0
#     for nota in lista_notas:
#         suma += nota
#     promedio = suma / len(lista_notas)
#     if promedio >= 70:
#         print("Aprobado")
#     else:
#         print("Reprobado")
# notas()

# def letras():
#     texto = input("ingrese un texto: ")
#     letra = input("ingrese la letra: ")
#     contador = 0 
#     for x in texto:
#         if x == letra:
#             contador += 1
#     print(f"La letra {letra} aparece {contador} veces en el texto.")
# letras()

# def edades():
#     lista_edades = [12,80,15,20,25,100]
#     menores = 0 
#     adultos = 0 
#     viejos = 0 

#     for i in lista_edades:
#         if i <= 17:
#             menores += 1
#         elif i <= 64:
#             adultos += 1
#         else:
#             viejos += 1

#     print(f"Menores: {menores}")
#     print(f"Adultos: {adultos}")
#     print(f"Mayores: {viejos}")
# edades()

# def tablas_multiplicar():
#     tabla = int(input("ingrese el numero: "))
#     for i in range(11):
#         n = tabla * i
#         print(f"{tabla} x {i} = {n}")
# tablas_multiplicar()

def numero_primo():
    numero = int(input("ingrese el numero: "))
    if numero < 2:
        print("no es primo")
        return
    
    for i in range(2,numero):
        if numero % i == 0:
           print("no es primo")
           return 
        
    print("si es primo")
numero_primo()
#------------------------------------------ bucle while-------------------------------------
