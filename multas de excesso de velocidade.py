velocidade = int(input('Qual a velocidade do veículo em km/h? '))
limite = 80
excedente = velocidade - limite
multa = excedente * 7
if velocidade > limite:
  print('a multa será de {} reais.'.format(multa))
else:
    print('O condutor não será multado.')


