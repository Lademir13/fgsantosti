dias = int(input())
data = [365 , 30 , 1 ]
tempo = []

N = dias

for espaco in data:
    if(espaco == 365):
     qtd = N // espaco   
     print(f"{qtd} ano")
     N = N % espaco
    elif(espaco == 30):
     qtd = N // espaco
     print(f"{qtd} messes")
     N = N % espaco
    else:
      qtd = N // espaco
      print(f"{qtd} dias")
