import random

print('Gerador de CPF (apenas para testes)')
while True:
    qtd = input('Quantos CPFs você deseja gerar? ')
    
    if not qtd.isdecimal() or int(qtd) == 0:
        print('Quantidade inválida, digite um número inteiro maior que zero.')
        continue

    qtd = int(qtd)

    for _ in range(qtd):

        # montando os dígitos de um CPF
        nove_digitos = ''
        for _ in range(9):
            nove_digitos += str(random.randint(0, 9))

        contador_1 = 10
        resultado = 0

        # Primeiro dígito verificador
        for digito in nove_digitos:
            resultado += int(digito) * contador_1
            contador_1 -=1

        digito_1 = (resultado * 10) % 11

        digito_1 = digito_1 if digito_1 <= 9 else 0

        # Segundo dígito verificador
        dez_digitos = nove_digitos + str(digito_1)
        contador_2 = 11
        resultado_2 = 0

        for digito in dez_digitos:
            resultado_2 += int(digito) * contador_2
            contador_2 -= 1

        digito_2 = (resultado_2 * 10) % 11
        
        digito_2 = digito_2 if digito_2 <= 9 else 0

        # montando o CPF completo
        novo_cpf = f'{nove_digitos}{digito_1}{digito_2}'
        print(novo_cpf)

    while True:
        escolha = input('Deseja gerar mais CPFs? [S]im ou [N]ão:').strip().lower()

        if escolha in ('s', 'n'):
            break
        
        print('Resposta inválida, digite "S" para sim ou "N" para não.')
        
    if escolha == 'n':
        print('Até a próxima.')
        break