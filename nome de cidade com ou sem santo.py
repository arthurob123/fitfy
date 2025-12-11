cidade = input('digite o nome de uma cidade: ')
cidade = cidade.title()
primeiro_nome = cidade.split()[0]

if primeiro_nome == 'Santo':
    print('verdadeiro')

elif primeiro_nome == 'São':
    print('verdadeiro')

elif primeiro_nome == 'Santa':
    print('verdadeiro')

else:
    print('falso')