soma = 0
quant = 0

temp = float(input())

while temp != 999:
    soma += temp
    quant += 1
    temp = float(input())

if quant == 0:
    print("Nenhum registro")
else:
    print("Quantidade:", quant)
    print("Média:", soma / quant)
