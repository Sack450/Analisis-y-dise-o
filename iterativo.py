def fibonacci(n): #Calcula el número de Fibonacci en la posición n utilizando un bucle iterativo.
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a

try:
    n = int(input("Ingresa la posición de la sucesión de Fibonacci que deseas (número entero): "))
    if n < 0:   # El programa solicita al usuario ingresar una posición en la secuencia de Fibonacci.
        print("Por favor, ingresa un número entero positivo.")
    else:
        fib_num = fibonacci(n)  #  Calcular y mostrar el número de Fibonacci en la posición `n`
        print(f"El número en la posición {n} de la sucesión de Fibonacci es: {fib_num}")
except ValueError:
    print("Entrada inválida. Por favor ingresa un número entero positivo.")
