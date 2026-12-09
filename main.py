movimentacao = {"valor": "", "tipo": "", "data": "", "descrição": "", "categoria": "", "status": ""}
movimentacao["Valor"] = float(input('Qual o valor da transação? '))
movimentacao["tipo"] = str(input('Qual o tipo da transação? '))
movimentacao["data"] = (input('Qual a data da transação? '))
movimentacao["descrição"] = str(input('Descreva a transação: '))
movimentacao["categoria"] = str(input('Qual a categoria da transação? '))
movimentacao["status"] = str(input('Qual o status da transação? '))

print(movimentacao)