n = int(input("Quantidade de números: "))

while n < 1 or n > 8:
    n = int(input("Digite novamente: "))

numeros = []

for i in range(n):
    num = float(input("Digite um número: "))
    numeros.append(num)

soma = sum(numeros)
media = soma / n

print(soma)
print(media)
