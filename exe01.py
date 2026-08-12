# Crie um sistema que recebe um número do usuário e 
# faça sua tabuada até o 10 (ou dinâmico).

numero_tabuada = float(input("Digite o número: "))

numero_limite = int(input("Digite o numero limite: "))

for i in range(1, numero_limite + 1):
    print(f"Digite o {i * numero_tabuada} número: ")

