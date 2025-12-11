print('Bem vindo ao portal do aluno, a média mínima é 6.0')
notamatematica= float(input('Nota em matemática: '))
notanatureza = float(input('Nota em ciencias da natureza: '))
notahumanas = float(input('Nota em ciencias humanas: '))
notaredacao = float(input('Nota em redaçao: '))
media= (notamatematica + notanatureza + notahumanas + notaredacao)/4
print(' A sua média foi',media)
if media >= 6:
    print('Aprovado')
else:
    print('Reprovado')




