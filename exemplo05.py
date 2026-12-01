
print('\nmédia de produção por funcionários')
print(40*"=")

try:
    total_produtos = float(input('vendidos: '))
    vendedores = int(inpt('qtd de vendedores: '))
    media = total_produtos / vendedores


except Exception as e:
    print(f'Erro inesperado!!! {e} ')

else:
    print(40*"=")
    print(f'media: {media}')

finally:
    print(f'Operação realizada com sucesso!')

print('\nPrograma encerrado')