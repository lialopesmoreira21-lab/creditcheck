aprovado = True
nome = input('digite o nome do cliente:')
idade = int(input('digite a idade do cliente:'))
if idade < 18:
    print('cliente não pode realizar o empréstimo, pois é menor de idade.')
    aprovado = False 
if idade > 65:
    print('cliente não pode realizar o empréstimo, pois é maior de 65 anos.')
    aprovado = False
salário = float(input('digite o salário do cliente:'))
if salário < 1500:
    print('cliente não possui a renda mínima exigida')
    aprovado = False
empréstimo = float(input('digite o valor do empréstimo que o cliente deseja receber:'))
if empréstimo <= 0:
    print('o valor do empréstimo deve ser maior que zero.')
    aprovado = False
if empréstimo > salário * 10:
    print('cliente não pode realizar o empréstimo, pois o valor solicitado é maior que 10 vezes o salário.')
    aprovado = False
prazo = int(input('digite o prazo do empréstimo em meses:'))
if prazo <= 0:
    print('o prazo do empréstimo deve ser maior que zero.')
    aprovado = False
if prazo > 60:
    print('cliente não pode realizar o empréstimo, pois o prazo solicitado é maior que 60 meses.')
    aprovado = False
if prazo < 6:
    print('o prazo mínimo é de 6 meses.')
    aprovado = False 
dívidas_pendentes = input('o cliente possui dívidas pendentes? (sim/não):').lower().strip()
if dívidas_pendentes.lower() == 'sim':
    print('cliente não pode realizar o empréstimo, pois possui dívidas pendentes.')
    aprovado = False
if dívidas_pendentes != 'sim' and dívidas_pendentes != 'não':
    print('resposta inválida.')
    aprovado = False
if prazo > 0 and salário > 0 and empréstimo > 0:
    parcela_mensal = empréstimo / prazo 
    comprometimento_da_renda = parcela_mensal / salário * 100
    if comprometimento_da_renda > 30:
        print('comprometimento da renda do cliente é maior que 30%, portanto o empréstimo não pode ser aprovado.')
        aprovado = False
else: 
    print('salário e prazo devem ser maiores que zero para calcular o comprometimento da renda.')
    aprovado = False
print('=' * 45)
print('       CREDITCHECK - ANÁLISE DE CRÉDITO')
print('=' * 45)
print(f'Cliente: {nome}')
print(f'Idade: {idade} anos')
print(f'Salário mensal: R$ {salário:.2f}')
print(f'Valor solicitado: R$ {empréstimo:.2f}')
print(f'Prazo: {prazo} meses')
if prazo > 0 and salário > 0:
    print(f'Parcela mensal: R$ {parcela_mensal:.2f}')
    print(f'Comprometimento da renda: {comprometimento_da_renda:.2f}%')

print('-' * 45)
if aprovado == True:
    print('o empréstimo foi aprovado com sucesso!')
else:
    print('o empréstimo foi recusado.')
    