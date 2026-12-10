transferencias = []

def adicionar_movimentacao():
    movimentacao = {
        "valor": float(input("Qual o valor da transação? ")),
        "tipo": input("Qual o tipo da transação? "),
        "data": input("Qual a data da transação? "),
        "descrição": input("Descreva a transação: "),
        "categoria": input("Qual a categoria da transação? "),
        "status": input("Qual o status da transação? ")
    }

    transferencias.append(movimentacao)

adicionar_movimentacao()

while True:
    resposta = input(
        "Deseja adicionar outra movimentação? (sim/não): "
    ).strip().lower()

    if resposta == "sim":
        adicionar_movimentacao()
    elif resposta in ("não", "nao"):
        print("Encerrando.")
        break
    else:
        print("Opção inválida, digite sim ou não.")

print(transferencias)