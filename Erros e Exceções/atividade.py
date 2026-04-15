def soma_segura(a, b):
    try:
        resultado = a + b
        return resultado
    except TypeError:
        print("Entrada inválida")
        return 0


def divisao(x, y):
    try:
        return x / y
    except ZeroDivisionError:
        return "Não divida por zero!"