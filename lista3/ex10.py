numeros = []
for i in range(6):
    numero = int(input("Digite o numero inteiro: "))
    numeros.append(numero)

for numero in numeros:
    if numero % 2 == 0:
        print(numero)