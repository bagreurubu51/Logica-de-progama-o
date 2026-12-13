criancas = 0
adultos = 0
idosos = 0

for i in range(7):
    idade = int(input())

    if idade < 12:
        criancas += 1
    elif idade < 60:
        adultos += 1
    else:
        idosos += 1

print(criancas)
print(adultos)
print(idosos)
