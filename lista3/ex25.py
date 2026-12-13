quant = 0
maior = 0

num = int(input())

while num != 0:
    if num > 0:
        quant += 1

        if num > maior:
            maior = num

    num = int(input())

if quant == 0:
    print("Nenhum número válido")
else:
    print("Quantidade:", quant)
    print("Maior:", maior)
