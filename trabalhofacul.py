# definindo o valor do contrato
contrato = 2000

# valores base
apartamento = 700
casa = 900
estudio = 1200

# escolher tipo de imóvel
tipo_imovel = ''
while tipo_imovel not in ['APARTAMENTO', 'CASA', 'ESTÚDIO']:
    tipo_imovel = input('''Escolha o tipo de imóvel:                   
APARTAMENTO (com 1 quarto)
CASA (com 1 quarto)
ESTÚDIO

Digite sua escolha: ''').upper()

    if tipo_imovel not in ['APARTAMENTO', 'CASA', 'ESTÚDIO']:
        print('Opção inválida!')

# definir valor base
if tipo_imovel == 'APARTAMENTO':
    valor_imovel = apartamento

elif tipo_imovel == 'CASA':
    valor_imovel = casa

elif tipo_imovel == 'ESTÚDIO':
    valor_imovel = estudio

print(f'\nValor base do imóvel: R$ {valor_imovel}')


# APARTAMENTO
if tipo_imovel == 'APARTAMENTO':

    # adicionar quarto
    resposta = ''
    while resposta not in ['S', 'N']:
        resposta = input('Adicionar mais um quarto por R$200? [S/N]: ').upper()
        if resposta not in ['S', 'N']:
            print('Digite apenas S ou N!')

    if resposta == 'S':
        valor_imovel += 200

    # adicionar garagem
    resposta = ''
    while resposta not in ['S', 'N']:
        resposta = input('Adicionar garagem por R$300? [S/N]: ').upper()
        if resposta not in ['S', 'N']:
            print('Digite apenas S ou N!')
      

    if resposta == 'S':
        valor_imovel += 300
   
#valor atual
    print(f'O valor atual é de R$ {valor_imovel}')

 #desconto
    resposta = ''
    while resposta not in ['S', 'N']:
       resposta = input('Possui crianças? se não tem recebe desconto de 5%, tem crianças? [S] ou [N]?: ').upper()
       if resposta not in ['S', 'N']:
         print('Digite apenas S ou N!')

    if resposta == 'N':
        desconto = valor_imovel * 0.05
        valor_imovel -= desconto

        print(f'Desconto aplicado com sucesso! o desconto é de R$ {desconto}')
    
#CASA
elif tipo_imovel == 'CASA':

    # adicionar quarto
    resposta = ''
    while resposta not in ['S', 'N']:
        resposta = input('Adicionar mais um quarto por R$250? [S/N]: ').upper()
        if resposta not in ['S', 'N']:
            print('Digite apenas S ou N!')

    if resposta == 'S':
        valor_imovel += 250

    # adicionar garagem
    resposta = ''
    while resposta not in ['S', 'N']:
        resposta = input('Adicionar garagem por R$300? [S/N]: ').upper()
        if resposta not in ['S', 'N']:
            print('Digite apenas S ou N!')

    if resposta == 'S':
        valor_imovel += 300

#valor atual
    print(f'O valor atual é de R$ {valor_imovel}')

#desconto
    resposta = ''
    while resposta not in ['S', 'N']:
       resposta = input('Possui crianças? se não tem recebe desconto de 5%, tem crianças? [S] ou [N]?: ').upper()
       if resposta not in ['S', 'N']:
         print('Digite apenas S ou N!')

    if resposta == 'N':
        desconto = valor_imovel * 0.05
        valor_imovel -= desconto

        print(f'Desconto aplicado com sucesso! o desconto é de R$ {desconto}')

#ESTÚDIO
elif tipo_imovel == 'ESTÚDIO':
    
    #adicionar 2 vagas de estacionamento
    resposta = ''
    while resposta not in ['S', 'N']:
        resposta = input('Deseja incluir 2 vagas de estacionamento por R$250? [S] ou [N]: ').upper()
        if resposta not in ['S', 'N']:
            print('Digite apenas S ou N!')

    if resposta == 'S':
        valor_imovel += 250

#adicionar vagas extras
    while True:
            try:
                vagas_extras = int(input('Quantas vagas extras deseja adicionar? (R$60 cada vaga, 0 para não adicionar mais vagas): '))
                
                if vagas_extras < 0:
                    print('Digite um número válido!')
                else:
                    valor_imovel += vagas_extras * 60
                    break
            except ValueError:
                print('Digite apenas números!') 

#valor atual
    print(f'O Valor atual é de R$ {valor_imovel}')


   #desconto              
    resposta =''
    while resposta not in ['S', 'N']:
       resposta = input('Possui crianças? se não recebe desconto de 5%, tem crianças? [S] ou [N]?:  ').upper()
       if resposta not in ['S', 'N']:
           print('Digite apenas S ou N!')

       if resposta == 'N':
           desconto = valor_imovel * 0.05
           valor_imovel -= desconto

           print(f'Desconto aplicado com sucesso! o desconto é de R$ {desconto}')

     
  
# RESULTADO FINAL
print('\n=======================================')
print(f'Valor final do imóvel: R$ {valor_imovel}')
print(f'Valor do contrato: R$ {contrato} (até 5x)')
print('=======================================')