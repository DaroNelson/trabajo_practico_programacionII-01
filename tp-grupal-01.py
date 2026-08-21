
# SECCION B EJER 1 

def realizar_calculo():
    operacion = input("ingrese la operacion (suma, resta, multiplicacion, division): ").lower()

    num1 =float (input("Ingrese el primer numero: "))
    num2 =float (input("Ingrese el segundo numero: "))

    if operacion == "suma":
        resultado = num1 + num2 
    elif operacion == "resta":
        resultado = num1 - num2 
    elif operacion == "multiplicacion":
        resultado = num1 * num2 
    elif operacion == "division":
         if num2 == 0:
             print(" no se puede dividir por cero")
             return
         resultado = num1/num2
    print("resultado:", resultado)

# realizar_calculo()

#  SECCION B EJER 2

# def numero_en_orden_ascendente(numero):
#     texto = str(numero)
#     digitos = [int(d) for d in texto]

#     for i in range(len(digitos) - 1):
#         if digitos[i] > digitos[i + 1]:
#             return False

#     return True

# print(numero_en_orden_ascendente(1235))  
# print(numero_en_orden_ascendente(1325))   
# print(numero_en_orden_ascendente(7))      

#  SECCION B EJER 3
def numeros_impares_juntos(entrada):
    resultado = ""

    for numero in entrada:
        if numero % 2 !=0:
            resultado += str(numero) + ","
    return resultado [:-1]     

entrada = [1, 2, 3, 4, 5, 6, 7, 8] 

# print (numeros_impares_juntos(entrada))
          
#  SECCION B EJER 4

def lista_elementos_en_comun(lista1, lista2):
    comunes = []
    for elemento in lista1:
        if elemento in lista2 and elemento not in comunes:
            comunes.append(elemento)
    print(comunes)

lista1 = [1, 2, 3, 4, 5]
lista2 =[3, 4, 6, 7, 8]

lista_elementos_en_comun(lista1, lista2)

#  SECCION B EJER 5

def clave_valida(clave):
    if len(clave) < 6 or len(clave) > 20:
      return False

    if " " in clave:
        return False
    tiene_numero = False
    
    for caracter in clave:
        if caracter >= "0" and caracter <= "9":
            tiene_numero = True

    if tiene_numero == False:
        return False

    return True


clave = input("Ingrese una clave: ")

print(clave_valida(clave))

# SECCION B EJER 6 

def persona_mayor_edad(edad):
    return edad >18


