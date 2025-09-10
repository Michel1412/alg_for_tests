# Algoritmo para calcular a situação do aluno com base em 4 notas

# Leitura das 4 notas
notas = []
for i in range(1, 5):
    while True:
        nota = float(input(f"Digite a nota {i}: "))
        if 0.0 <= nota <= 10.0:
            break
        else:
            print("Nota inválida. Digite um valor entre 0.0 e 10.0")
    notas.append(nota)

media = sum(notas) / 4

if media >= 7.0:
    print("Aluno aprovado por média.")
elif media >= 4.0:
    print("Aluno em final.")
else:
    print("Aluno reprovado.")