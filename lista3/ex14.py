codigo_numerico = 2468
tentativa = int(input("Digite o codigo numerico: "))
while tentativa != 2468:
    tentativa = int(input("Incorreto, digite o codigo numerico corretamente: "))
if tentativa == codigo_numerico:
    print("O codigo é valido")
else:
    print("Codigo invalido")