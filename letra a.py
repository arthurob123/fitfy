frase = str(input('Digite um texto qualquer: ')).lower()
print('Quantidade de vezes que A aparece na frase: {}'.format(frase.count('a')))
frase = frase.replace(' ', '')
if frase.count('a')>1:
  print('A letra A aparece primeiro na posição: {} '.format(frase.find('a')+1))
  print('A letra A aparece por último na posição: {} '.format(frase.rfind('a')+1))
elif frase.count('a')==0:
    print('Não existe a letra A na frase')
else:
    print('A letra A aparece na posição: {} '.format(frase.count('a')+1))