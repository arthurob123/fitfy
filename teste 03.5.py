import math

print('Tipos de triângulo: equilatero, retangulo, isoceles, escaleno')
tipo = str(input('Qual é o tipo de triângulo? '))

if tipo == 'equilatero':
  lado = float(input('Qual é a medida do lado?'))
  area = (lado ** 2 * math.sqrt(3))/4
  print ('A area do triangulo equilatero vale', area)

elif tipo == 'retangulo':
  cateto1 = float(input('Qual a medida do cateto 1?'))
  cateto2 = float(input('Qual a medida do cateto 2?'))
  area = (cateto1 * cateto2)/2
  print ('A area do triangulo retangulo vale:', area)

elif tipo == 'isoceles':
  altura = float(input('Qual é a medida da altura? '))
  base = float(input('Qual a medida da base? '))
  area = (base * altura)/2
  print('A área do triangulo isoceles vale', area )

else:
    altura = float(input('Qual a  medida da altura? '))
    base = float(input('Qual a medida da base? '))
    area = (base * altura)/2
    print('A área do triangulo escaleno vale', area)








