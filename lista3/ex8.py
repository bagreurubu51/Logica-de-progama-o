numeros = []
for i in range(5):
    idade = int(input("Escreva a idade do estudante: "))
    numeros.append(idade)


for idade in numeros:
    if idade >=16:
        print(idade)
