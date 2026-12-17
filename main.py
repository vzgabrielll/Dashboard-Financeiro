
import math

transferencias = []

#Função que define o status da movimentação
def definir_status():
    while True:
        status = input(
            "Qual o status da transação? (Pago/Pendente): "
        ).strip().lower()

        if status in ("pago", "pendente"):
            return status
        else:
            print("Opção inválida, digite pago ou pendente.")

#Função que define o tipo da movimentação
def escolher_tipo():
    while True:
        tipo = input(
            "Qual o tipo da movimentação? (entrada/saída): "
        ).strip().lower()

        if tipo == "entrada":
            return tipo            
        elif tipo in ("saída", "saida"):
            return 'saída'
        else:
            print("Opção inválida, digite entrada ou saída.")

#Função que calcula o saldo
def calcular_saldo(somente_pagas = True):
    
    saldo = 0

    for movimentacao in transferencias:
        if not somente_pagas or movimentacao["status"] == "pago":
            if movimentacao["tipo"] == "entrada":
                saldo += movimentacao["valor"]
            elif movimentacao["tipo"] == "saída":
                saldo -= movimentacao["valor"]

    return saldo

#Função que calcula o total das entradas
def calcular_total(tipo):
    total = 0

    for movimentacao in transferencias:
        if movimentacao["tipo"] == tipo:
            total += movimentacao["valor"]

    return total

#Função que mostra o extrato
def mostrar_extrato():
    saldo_real = calcular_saldo(somente_pagas=True)
    saldo_previsto = calcular_saldo(somente_pagas=False)
    print(f'Saldo real: R$ {saldo_real:.2f}')
    print(f'Saldo previsto: R$ {saldo_previsto:.2f}')

    total_entradas = calcular_total("entrada")
    total_saidas = calcular_total("saída")
    print(f'Total de entradas: R$ {total_entradas:.2f}')
    print(f'Total de saídas: R$ {total_saidas:.2f}')

#Função que adiciona uma movimentação
def adicionar_movimentacao():
    while True:
        try:
            valor = input('Qual o valor da transação? ').replace(",", ".")
            valor = float(valor)
            if valor > 0 and math.isfinite(valor):
                break
            print('Somente valores acima de zero são aceitos.')
        except ValueError:
            print('Valor inválido. digite um número, como 25,50.')

    movimentacao = {
        "valor": valor,
        "tipo": escolher_tipo(),
        "data": input("Qual a data da transação? "),
        "descrição": input("Descreva a transação: "),
        "categoria": input("Qual a categoria da transação? "),
        "status": definir_status()
    }

    transferencias.append(movimentacao)


#Menu de seleção
while True:
    opcao = input(
        "Digite uma das opções abaixo para prosseguir:\n\n"
        "1 - Adicionar transação\n"
        "2 - Ver extrato\n"
        "0 - Sair\n\n"
        
    ).strip()

    if opcao == "1":
        adicionar_movimentacao()
        while True:
            resposta = input(
                "Deseja adicionar outra movimentação? (sim/não): "
            ).strip().lower()

            if resposta == "sim":
                adicionar_movimentacao()
            elif resposta in ("não", "nao"):
                print("Voltando ao menu.")
                break
            else:
                print("Opção inválida, digite sim ou não.")
    elif opcao == "2":
        mostrar_extrato()
    elif opcao == "0":
        break
    else:
        print("Opção inválida, tente novamente.")

