# Solicita o valor da compra
valor_compra = float(input("Digite o valor da compra: R$ "))

# Verifica se há direito a desconto
if valor_compra > 100:
    print("Você tem direito a um desconto!")
else:
    print("Compra abaixo de R$100. Sem direito a desconto.")
