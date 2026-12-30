import re # expressão regular

print('Validador de CPF')

while True:
    cpf = input('Digite um CPF: ')
    
    # remove tudo que não for número
    cpf = re.sub(r'[^0-9]','',cpf)

    # validação inicial
    if len(cpf) != 11:
        print('\nCPF inválido, seu CPF deve conter onze dígitos numéricos.\n')
        continue

    # tratamento de casos como 111.111.111-11
    eh_repeticao = cpf == cpf[0] * len(cpf)

    if eh_repeticao:
        print('\nCPF inválido, seu CPF é composto apenas por dígitos idênticos.\n')
        continue

    # Primeiro dígito verificador
    nove_digitos = cpf[:9]
    contador_1 = 10
    resultado = 0

    # multiplicação regressiva e soma dos valores
    for digito in nove_digitos:
        resultado += int(digito) * contador_1
        contador_1 -= 1

    digito_1 = (resultado * 10) % 11  # multiplicação e resto

    # se o resto for 10, o dígito é 0
    digito_1 = digito_1 if digito_1 <= 9 else 0
    
    print(f'O primeiro dígito verificador calculado é: {digito_1}')

    # Segundo dígito verificador
    dez_digitos = nove_digitos + str(digito_1)
    contador_2 = 11
    resultado_2 = 0

    for digito in dez_digitos:
        resultado_2 += int(digito) * contador_2
        contador_2 -= 1

    digito_2 = (resultado_2 * 10) % 11

    # mesma lógica apresentada no primeiro dígito
    digito_2 = digito_2 if digito_2 <= 9 else 0

    print(f'O segundo dígito verificador calculado é: {digito_2}')

    novo_cpf = f'{nove_digitos}{digito_1}{digito_2}'

    # validação final
    if cpf == novo_cpf:
        print(f'\nO CPF {novo_cpf} é válido\n')
    else:
        print(f'\nInformados: {cpf[9]} e {cpf[10]} | Calculados: {digito_1} e {digito_2}')
        print('\nO CPF inserido é inválido\n')

    while True:
        escolha = input('Deseja validar outro CPF? [S]im ou [N]ão: ').strip().lower()

        if escolha in ('s', 'n'):
            break
        # respostas inválidas
        print('Resposta inválida, digite apenas "S" para sim ou "N" para não.')

    if escolha == 'n':
        print('Até a próxima.')
        break