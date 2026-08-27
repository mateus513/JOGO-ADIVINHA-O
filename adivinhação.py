import random

numero = random.randint(1, 100)
tentativas = 5

print("JOGO DA ADIVINHAÇÃO!")

while tentativas > 0:
    chute = int(input("digite sua tentativa: "))
  
    if chute == numero:
        print("você acertou!")
        break  # Encerra o jogo ao acertar
    elif chute > numero:
        print("numero secreto e menor")
        tentativas -= 1
    else:
        print("numero secreto e maior")
        tentativas -= 1

if tentativas == 0:
    print(f"Suas tentativas acabaram! O número era {numero}.")