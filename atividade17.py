n1 = float(input("Digite o primeiro número: "))
n2 = float(input("Digite o segundo número: "))

if n2 != 0:
    if n1 % n2 == 0:
        print(f"{n1} é divisível por {n2}")
    else:
        print(f"{n1} não é divisível por {n2}")
else:
    print("Não é possível dividir por 0")

