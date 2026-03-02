# importação da bliblioteca
import random
#sorteio do número aleátorio
numero = random.randint(0,)
errou = True
tentativas_max = 3

tentativas = 1
while(tentativas <=3):
    print ('tentativas:', tentativas)
    chute = int(input('digite o seu chute (0 a 10):'))
    if chute == numero:
        print('parabens, você é o bonzão mesmo')
        break
    else:
        print("você errou")
        tentativas = tentativas + 1 

    if errou == True:
            print( 'o numero sorteado era:', numero) # mostra pra quem errou
print('### fim de jogo ###')
