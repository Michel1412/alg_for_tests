# Algoritmo para calcular o máximo divisor comum (MDC) pelo método de Euclides

def mdc(a, b):
    while b != 0:
        resto = a % b
        a = b
        b = resto
    return a

# Leitura dos números
num1 = int(input("Digite o primeiro número: "))
num2 = int(input("Digite o segundo número: "))

resultado = mdc(num1, num2)
print(f"O máximo divisor comum é: {resultado}")