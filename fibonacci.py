import sys

def fibonacci():  #generador que produce la secuencia infinita de Fibonacci. La secuencia comienza en 0 y 1
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b

try:
    fib_gen = fibonacci() # Crear el generador de Fibonacci
    for fib_num in fib_gen:  # Iterar sobre el generador e imprimir cada número de Fibonacci
        print(fib_num)
except (MemoryError, OverflowError): #Si la secuencia sigue indefinidamente, podría consumir demasiada memoria o sobrepasar los 
    #límites de los enteros. En esos casos, el programa muestra un mensaje de error y finaliza.
    print("¡Se ha alcanzado el límite de la computadora!")
except KeyboardInterrupt: #Captura la interrupción del usuario (Ctrl+C) y finaliza el programa de manera amigable, mostrando un mensaje.
    print("\nCálculo interrumpido por el usuario.")

