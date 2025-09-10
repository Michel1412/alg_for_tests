def fatorial(x):
    resultado = 1
    for i in range(2, x + 1):
        resultado *= i
    return resultado

def combinatoria(n, k):
    if n < k:
        return "Erro: n deve ser maior ou igual a k."
    return fatorial(n) // (fatorial(k) * fatorial(n - k))

# Exemplo de uso:
n = int(input("Digite o valor de n: "))
k = int(input("Digite o valor de k: "))

resultado = combinatoria(n, k)
print(f"C({n}, {k}) = {resultado}")