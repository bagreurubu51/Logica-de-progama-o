quant = 0
soma = 0

for i in range(10):
    num = int(input())

    if num % 3 == 0 and num % 5 == 0:
        quant += 1
        soma += num

print("Quantidade:", quant)
print("Soma:", soma)
