soma = 0
quant = 0

for i in range(5):
    nota = float(input())

    while nota < 0 or nota > 10:
        nota = float(input())

    soma += nota

    if nota >= 6:
        quant += 1

print("Média:", soma / 5)
print("Notas acima ou iguais a 6:", quant)
