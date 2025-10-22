# Calculadora Inteligente com repetição

while True:
    num1 = float(input('Digite o primeiro número: '))
    num2 = float(input('Digite o segundo número: '))
    operacao = input('Digite a operação: ')

    soma = num1 + num2
    subtracao = num1 - num2
    multiplicacao = num1 * num2
    divisao = num1 / num2

    if operacao == 'soma' or operacao == '+' or operacao == 'Soma':
        print(f'O resultado da soma é: {soma}')
    elif operacao == 'subtração' or operacao == '-' or operacao == 'Subtração':
        print(f'O resultado da subtração é: {subtracao}')
    elif operacao == 'multiplicação' or operacao == '*' or operacao == 'Multiplicação':
        print(f'O resultado da multiplicação é: {multiplicacao}')
    elif operacao == 'divisão' or operacao == '/' or operacao == 'Divisão':
        print(f'O resultado da divisão é: {divisao}')
    else:
        print('Operação inválida')

    continuar = input('Deseja realizar outra operação? (s/n): ')
    if continuar.lower() != 's':
        break
