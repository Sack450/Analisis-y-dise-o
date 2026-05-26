n = 65365

def fibonacci_iterativo(n):
    if n <= 0:
        return "La posición debe ser un número entero positivo"
    elif n == 1:
        return 0
    elif n == 2:
        return 1
    else:
        a, b = 0, 1
        for _ in range(2, n):
            a, b = b, a + b
        return b

print(f"El número en la posición {n} es: {fibonacci_iterativo(n)}")


