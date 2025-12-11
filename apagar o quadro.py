import random
aluno1 = str(input('Digite o nome de um dos alunos: '))
aluno2 = str(input('Digite o nome de um dos alunos: '))
aluno3 = str(input('Digite o nome de um dos alunos: '))
aluno4 = str(input('Digite o nome de um dos alunos: '))
lista = [aluno1, aluno2, aluno3, aluno4]
sorteado = random.choice(lista)
print('O aluno sorteado foi',sorteado)