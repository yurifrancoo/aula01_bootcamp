# Criar um programa onde o usuário digite dois valores e apareça a soma

print('=' * 15,'Início do programa', '=' * 15)
while True:
    try:
        n1 = input('Digite um numero: ').strip()

        if not n1.isdigit():
            raise ValueError('Você não digitou números\n')
    except Exception as e:
        print(f'Erro: {e}\n')
    else:
        print('Número armazenado com sucesso\n')
        break

print('-' * 45)

while True:
    try:
        n2 = input('Digite um numero: ').strip()

        if not n2.isdigit():
            raise ValueError('Você não digitou números\n')
    except Exception as e:
        print(f'Erro: {e}\n')
    else:
        print('Número armazenado com sucesso\n')
        break

print(f'{n1} + {n2} = {int(n1) + int(n2)}')
print('=' * 15,'Fim do programa', '=' * 15)