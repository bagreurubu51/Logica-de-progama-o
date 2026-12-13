total = 0
quant = 0

preco = float(input())

while preco != 0:
    if preco > 0:
        total += preco
        quant += 1

    preco = float(input())

if quant == 0:
    print("Compra vazia")
else:
    print("Total:", total)
    print("Quantidade:", quant)
