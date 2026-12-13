maior = int(input())
pos = 1

for i in range(2, 8):
    num = int(input())

    if num > maior:
        maior = num
        pos = i

print("Maior:", maior)
print("Posição:", pos)
