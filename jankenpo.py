import random
from time import sleep
yn = input("Se acha com sorte?\n[s/n]?:")
sleep(1)
if yn == 's' or yn == 'sim' or yn == 'SIM' or yn == 'S':

    itens = ('Pedra','Papel','Tesoura')
    
    comp = random.randint(0,2)
    print ("JOGADOR vs COMPUTADOR")
    sleep(1)
    print("-="*10)
    print("Suas opções são:\n[ 0 ] Pedra\n[ 1 ] Papel\n[ 2 ] Tesoura")
    jog = int(input("Qual a sua jogada?:"))
    print("-="*10)
    print("JAN")
    sleep(1)
    print("KEN")
    sleep(1)
    print("PO!!")
    sleep(0.5)
    print("-="*10)
    print("O jogador jogou: {}".format(itens[jog]))

    print("O computador jogou: {}".format(itens[comp]))
    print("-="*10)
    sleep(2)
    if comp == 0:
        if jog == 0:
            print("EMPATE")
        elif jog == 1:
            print("GANHOU!!")
        elif jog == 2:
            print("PERDEU!!")
        else:
            print("jogada inválida!!")
    elif comp == 1:
        if jog == 0:
            print("PERDEU!!")
        elif jog == 1:
            print("EMPATE")
        elif jog == 2:
            print("GANHOU!!")
        else:
            print("jogada inválida!!")
    elif comp == 2:
        if jog == 0:
            print("GANHOU!!")
        elif jog == 1:
            print("PERDEU!!")
        elif jog == 2:
            print("EMPATE")
        else:
            print("Jogada inválida!!")
else:
    print("Então vai embora!")
