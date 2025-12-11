import random
sorteado = random.randint(1, 100)

while True:
    numero = int(input('digite um numero: '))
    if numero > sorteado:
        print('alto')
    elif numero < sorteado:
        print('baixo')
    else:
        print('parabens, voce acertou')
        break








