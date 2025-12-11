nome = input("Qual o seu nome?")

print(nome.upper())
print(nome.lower())

nome.replace(" ", "")
print(len(nome))

primeiro_nome = nome.split()[0]
print(len(primeiro_nome))
