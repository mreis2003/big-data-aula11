# executtar por 3 vezes

for i in range(3):

    print('\nmédia de produção por funcionários')
    print(40*"=")

try:
    total_produtos = float(input('vendidos: '))
    vendedores = int(inpt('qtd de vendedores: '))
    media = total_produtos / vendedores
    print(f'média: {media} ')

except Exception as e:
    print(f'Erro inesperado!!! {e} ')

