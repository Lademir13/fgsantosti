
nome = input().strip()
salario = float(input().strip())
bonus = float(input().strip())
 
salariofinal = salario + (bonus * 0.15)
 
print(f"TOTAL = R$ {salariofinal:.2f}")