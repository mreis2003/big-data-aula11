saldo = 1000 
saldo_atual = saldo

try: 
    saque = float(input('Informe o valor do saque '))
    if saque < 10:
        print('valor abaixo do mínimo')
    elif saque> saldo:
        print('Saldo insuficiente')

    else: 
        saldo_atual = saldo - saque
        print('Saque realizado')
       

except ValueError:
        print('Valor inválido')

except Keyboardinterrupt:
        print(f'Operação Cancelada pelo usuário')

     
finally:
        print('saldo atual: R$', saldo_atual)
        print('Operação encerrada') 
