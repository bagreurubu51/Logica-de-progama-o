numeros = []
for i in range(6):
    numero = int(input("Digite o seu numero inteiro: "))
    numeros.append(numero)

for numero in numeros:
    if numero >0:
        print(numero, "Numero positivo")
    elif numero == 0:
     print(numero, "Seu numero é zero")
    else:
     print(numero, "Seu numero é negativo")