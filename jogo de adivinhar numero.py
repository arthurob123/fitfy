import random
numero_secreto = random.randint(1, 100)

while True:
    palpite = int(input("Digite um numero entre 1 e 100: "))
    if palpite < numero_secreto:
        print('Muito baixo!')
    elif palpite > numero_secreto:
        print('Muito alto!')
    else:
        print('Correto!')
        break