import math

A = print(float(input("primiero numero? ")))
B = print(float(input("segundo numero? ")))
C = print(float(input("terceiro numero? ")))

delta = B*B - 4*A*C

if A == 0 or delta < 0:
    print("Impossivel calcular")
    
else:
    R1 = (-B + math.sqrt(delta)) / (2*A)
    R2 = (-B - math.sqrt(delta)) / (2*A)
    print(f"R1 = {R1:.5f}")
    print(f"R2 = {R2:.5f}")
   
