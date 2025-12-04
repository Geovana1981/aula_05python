#1: Positivo, Negativo, ou Neutro

# numero = int(input("Digite um número para verificação: "))

# match numero:
#     case numero if numero > 0:
#         print("O número é positivo")
#     case numero if numero < 0:
#         print("O número é negativo")
#     case numero if numero == 0:
#         print("O número é neutro")

#----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------#
# #2: Valor monetário de Vendas

# valor = float(input("Iforme o valor monetário da venda realizada: "))

# match valor:
#     case valor if valor < 100:
#         print("Sua venda foi: Pequena")
#     case valor if valor > 100 and valor < 499:
#         print("Sua venda foi: Média")
#     case valor if valor >= 500:
#         print("Sua venda foi: Grande")

#----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------#
#3: Usuário

# menu = int(input("Escolha uma das opções abaixo:\n1- Criar Usúario\n2-Editar usuário\n3-Visualizar usuário\n4-Deletar usuário\nOpção: "))

# match menu:
#      case 1:
#          print("Você pressionou a opção 1. Você será redirecionado(a) para criar um novo usuário.\nRedirecionando...")
#      case 2:
#          print("Você pressionou a opção 2. Você será redirecionado(a) para editar um usuário existente.\nRedirecionando...")
#      case 3:
#          print("Você pressionou a opção 3. Você será redirecionado(a) para visualizar um usuário existente.\nRedirecionando...")
#      case 4:
#          print("Você pressionou a opção 4. Você será redirecionado(a) para deletar um usuário existente.\nRedirecionando...")

#---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------#
#4:

# valor = float(input("Informe o valor total da sua compra: "))

# pagamento = input("Digite a forma de pagamento desejada: ")

# match pagamento:
#     case "Débito":
#         desconto = valor * 0.08
#         total = valor - desconto
#         print(f"Valor original: {valor}\nForma de pagamento: Débito\nValor final (Desconto de 8% aplicado): {total:.2f}")
#     case "Crédito":
#         acrescimo = valor * 0.07
#         total = valor + acrescimo
#         print(f"Valor original: {valor}\nForma de pagamento: Crédito\nValor final (Acréscimo de 7% aplicado): {total:.2f}")
#     case "Pix":
#         desconto = valor * 0.12
#         total = valor - desconto
#         print(f"Valor original: {valor}\nForma de pagamento: Pix\nValor final (Desconto de 12% aplicado): {total:.2f}")
#     case _:
#         print("Opção Inválida")
#     case "Dinheiro":
#         desconto = valor * 0.15
#         total = valor - desconto
#         print(f"Valor original: {valor}\nForma de pagamento: Dinheiro\nValor final (Desconto de 15% aplicado): {total:.2f}")
#---------------------------------------------------------------------------------------------------------------------------------------------------------------------#