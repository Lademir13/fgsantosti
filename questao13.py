# Leitura dos valores A, B e C
A, B, C = map(float, input().split())

pi = 3.14159

# a) área do triângulo retângulo (base A, altura C)
triangulo = (A * C) / 2.0

# b) área do círculo de raio C
circulo = pi * (C ** 2)

# c) área do trapézio (bases A e B, altura C)
trapezio = ((A + B) * C) / 2.0

# d) área do quadrado (lado B)
quadrado = B ** 2

# e) área do retângulo (lados A e B)
retangulo = A * B

# Exibição dos resultados
print(f"TRIANGULO: {triangulo:.3f}")
print(f"CIRCULO: {circulo:.3f}")
print(f"TRAPEZIO: {trapezio:.3f}")
print(f"QUADRADO: {quadrado:.3f}")
print(f"RETANGULO: {retangulo:.3f}")