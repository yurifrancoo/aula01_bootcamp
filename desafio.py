# 1. O programa deve começar solicitando ao usuário que insira seu nome.
print('=' * 15,'Início do programa', '=' * 15)
CONSTANTE_KPI = 1000
MINIMO_BONUS = 0
MAXIMO_BONUS = 100
pontuacao = [',', '.', '-', '=', '!', '@', '#', '$', '%', '&', '¨', '{', '}', '[', ']', '/', ':', ';', '?', '*', '+', 'º', 'ª', '°']

while True:
    try:
        nome = input('Informe o seu nome: ')
        nome = nome.strip()
        for caracter in nome.lower():
            if caracter in pontuacao:
                raise ValueError('Nome com caracteres especiais! Tente novamente...\n')
            elif caracter.isdigit():
                raise ValueError('Nome com números! Tente novamente...\n')
    except Exception as e:
        print(f'Erro: {e}\n')
    else:
        print('Dado inserido no sistema!\n')
        break

# 2. Em seguida, o programa deve pedir ao usuário para inserir o valor do seu salário. Considere que este valor pode ser um número decimal.
while True:
    try:
        salario = input('Informe o seu salário (R$): ')
        salario = salario.replace(',', '.')
        
        if salario.count('.') > 1:
            raise ValueError('O salário está com separadores decimais incorretos. Tente novamente...\n')
        elif float(salario) < 0:
            raise ValueError('Não é permitido valores negativos. Tente novamente...\n')
        elif not salario.replace('.', '').isdigit():
            raise ValueError('O salário inserido não é válido. Tente novamente...\n')
 
    except Exception as e:
        print(f'Erro: {e}\n')
    else:
        print('Dado inserido no sistema!\n')  
        break

# 3. Depois, o programa deve solicitar a porcentagem do bônus recebido pelo usuário, que também pode ser um número decimal.
while True:
    try:
        bonus = input(r'Informe a porcentagem de bônus recebido ( 0% a 100%): ')
        bonus = bonus.replace(',', '.')

        if bonus.count('.') > 1:
            raise ValueError('O bônus está com separadores decimais incorretos. Tente novamente...\n')
        elif float(bonus) < MINIMO_BONUS or float(bonus) > MAXIMO_BONUS:
            raise ValueError('Não é permitido um bônus fora do intervalo especificado. Tente novamente...\n')
        elif not bonus.replace('.', '').isdigit():
            raise ValueError('O bônus inserido não é válido. Tente novamente...\n')
    except Exception as e:
        print(f'Erro: {e}\n')
    else:
        print('Dado inserido no sistema!\n')  
        break

# 4. O cálculo do KPI do bônus de 2024 é de 1000 + salario * bônus
kpi = CONSTANTE_KPI + float(salario) * (float(bonus) / 100)

# 5. Finalmente, o programa deve imprimir uma mensagem no seguinte formato: "Olá [nome], o seu valor bônus foi de 5000".
print('=' * 47)
print(f'Olá {nome}, o seu valor bônus foi de R${kpi:.2f}')
print('=' * 15,'Fim do programa', '=' * 15)