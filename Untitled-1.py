import time 
import os 
def apeend():
    with open("diario.txt","a") as file:
        oqvai=input("escreve aqui oque queres ADICIONAR ao teu diario!:\n\n")    
        
        file.write(oqvai)
def reed():
    with open("diario.txt","r") as file:
        conteudo=file.read()
        print("Aqui está tudo o que voce escreveu no seu diario:\n",conteudo)
def wrute():
    with open("diario.txt","w") as file:
        oqvai=input("VAIS ALTERAR TODO O TEU DIARIO AGORA ESCREVE AQUI OQ TU QUERES QUE ESTEJA NO DIARIO:\n\n")    
        
        file.write(oqvai)
def altera():
    with open("password.txt","w") as file:
        oqvai=input("Altera a tua passe em baixo:\n\n")    
        
        file.write(oqvai)
if not os.path.exists("password.txt"):
    password=input("Escolha a sua password:")
    with open("password.txt","w") as file:
        file.write(password)
with open("password.txt","r") as file:
    password=file.read()
password1=input("Digite aqui a sua password:")
while password==password:
    if password1 != password:
        print("erraste tenta novamente em 10 s")
        for x in range(1,11):
            print(x)
            time.sleep(1)
        password1=input("Digite aqui a sua password:")
    else:
        escolha=int(input("1-Adicionar\n2-ler\n3-reescrever(removera tudo do seu diario atual)\n4-Alterar passe\nEscreva aqui:"))
        if escolha==1:
            apeend()
        if escolha==2:
            reed()
        if escolha==3:
            wrute()
        if escolha==4:
            altera()
    