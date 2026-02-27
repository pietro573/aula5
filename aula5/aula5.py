# importação da bliblioteca
import random
#sorteio do número aleátorio
numero = random.randint(0,10)

#teste
#print(numero)

tentativas = 1
while(tentativas <=3):
    print ('tentativas:', tentativas)
    chute = int(input('digite o seu chute (0 a 10):'))
    if chute == numero:
        print('parabens, você é o bonzão mesmo')
        break
    else:
            print('errou :(')
            tentativas = tentativas + 1 
print('### fim de jogo ###')