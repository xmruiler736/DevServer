#!/usr/bin/env python

'''
numero1 = int(input("Primer numero: "))
numero2 = int(input("Segundo numero: "))

if numero1 > numero2:
    print("El numero ", numero1, " es mayor que ", numero2)
    for i in range(numero2, numero1 + 1):
        print(i)
elif numero2 > numero1:
    print("El numero ", numero2, " es mayor que ", numero1)
    for i in range(numero1, numero2 + 1):
        print(i)
else:
    print("Son iguales")

print("La media es: ", (numero1 + numero2) / 2)
'''

totalNums = int(input("Cuantos numeros quieres introducir: "))
lista = []

for i in range(totalNums):
    inputValue = int(input("Introduce un numero:"))
    lista.append(inputValue)

print(lista)

suma = 0
for i in lista:
    suma += i

print("La media es: ", suma / totalNums)

#media = sum(lista) / totalNums

index = int(input("Introduce el a buscar: "))
print("Su posicion es:", lista.index(index) + 1)

lista.sort()

print(lista)

lista2 = [56, 72, 3, 7, 8]
listaFinal = []

listaFinal.append(lista)
listaFinal.append(lista2)

listaFinal.sort()
print(listaFinal)
