#1:

# codigo = int(input("Digite o código de origem do produto:"))

# match codigo:
#     case 1:
#         print("Produto originário da região: Sul")
#     case 2:
#         print("Produto originário da região: Norte")
#     case 3:
#         print("Produto originário da região: Leste")
#     case 4:
#         print("Produto originário da região: Oeste")
#     case 5 | 6:
#         print("Produto originário da região: Nordeste")
#     case 7 | 8 | 9:
#         print("Produto originário da região: Sudeste")
#     case 10:
#         print("Produto originário da região: Centro-Oeste")
#     case 11:
#         print("Produto originário da região: Noroeste")
#     case _:
#       print("Produto Importado")  

#---------------------------------------------------------------------------------------------------------------------------------------------------------------------#
#2:

# valor = float(input("Informe o valor total da sua compra: "))

# pagamento = input("Digite a forma de pagamento desejada: ")

# match pagamento:
#     case "À vista":
#         desconto = valor * 0.1
#         total = valor - desconto
#         print(f"Valor original: {valor}\nForma de pagamento: À vista\nValor final (Desconto de 10% aplicado): {total:.2f}")
#     case "Pix":
#         print(f"Valor original: {valor}\nForma de pagamento: Pix\nValor final (Sem alteração no valor): {valor}")
#     case "Débito":
#         acrescimo = valor * 0.05
#         total = valor + acrescimo
#         print(f"Valor original: {valor}\nForma de pagamento: Débito\nValor final (Acréscimo de 5% aplicado): {total:.2f}")
#     case "Crédito":
#         acrescimo = valor * 0.08
#         total = valor + acrescimo
#         print(f"Valor original: {valor}\nForma de pagamento: Crédito\nValor final (Acréscimo de 8% aplicado): {total:.2f}")
#     case "Cheque":
#         acrescimo = valor * 0.12
#         total = valor + acrescimo
#         print(f"Valor original: {valor}\nForma de pagamento: Cheque\nValor final (Acréscimo de 12% aplicado): {total:.2f}")
#     case _:
#         print("Opção Inválida")

#---------------------------------------------------------------------------------------------------------------------------------------------------------------------#
#3:

# nota1 = float(input("Digite a nota da primeira avaliação: "))
# nota2 = float(input("Digite a nota da segunda avaliação: "))
# opt = float(input("Digite a nota da avaliação optativa (-1 se não fez): "))

# if opt != -1:
#     menor = min(nota1, nota2)
    
#     if menor == nota1:
#         nota1 = opt
#     else:
#         nota2 = opt

# media = (nota1 + nota2) / 2

# if media >= 6.0:
#     situacao = "Aprovado"
# elif 3 <= media < 6:
#     situacao = "Recuperação"
# else:
#     situacao = "Reprovado"

# print(f"Média: {media:.2f}")
# print(f"Situação: {situacao}")

