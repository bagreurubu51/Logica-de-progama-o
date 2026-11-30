numeros = []
soma = 0
for i in range(4):
    nota = int(input("Escreva a nota: "))
    numeros.append(nota)
    soma = soma + nota


media = soma / 4

print(media)
