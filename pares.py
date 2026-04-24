pares = 0
impares = 0
zeros = 0

while True:
    num = int(input("Digite um número (999 para parar): "))
    
    if num == 999:
        break
    elif num % 2 == 0:
        pares += 1
    elif num % 2 != 0:
        impares += 1
    else:
        zeros += 1

print("Pares:", pares)
print("Impares:", impares)
print("Zeros:", zeros)