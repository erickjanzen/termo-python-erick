import random


with open ('dist/palavras.txt', 'r', encoding='utf-8') as arquivo:
        palavras = arquivo.read().splitlines()

# read() lê as palavras que estao no arquivo e transformam em uma string
# splitlines() divide cada string em uma lista que deixa cada elemento em uma linha separada

def obter_dicas(tentativa, palavra_secreta):

    fundo_verde = "\033[1;37;42m"
    fundo_cinza = "\033[1;37;100m"
    fundo_amarelo = "\033[1;37;43m"
    limpar_cor = "\033[0m"

 # isso cria uma lista de 5 campos, onde vou deixar as letras que ja foram classificadas
    cores_finais = [None] * 5

    letras_restantes = list(palavra_secreta)

    for i in range(5):
        if tentativa[i] == palavra_secreta[i]:
            cores_finais[i] = f"{fundo_verde} {tentativa[i]} {limpar_cor} "
            letras_restantes[i] = None

    for i in range(5):

        # se o campo estiver diferente de none, ele vai pular
        if cores_finais[i] is not None:
            continue

        if tentativa[i] in letras_restantes:
            cores_finais[i] = f"{fundo_amarelo} {tentativa[i]} {limpar_cor} "
            letras_restantes.remove(tentativa[i])
        else: 
            cores_finais[i] = f"{fundo_cinza} {tentativa[i]} {limpar_cor} "
    resultado = "".join(cores_finais)
    print(resultado) 
    return resultado

pontuacao = 0 

while True:
    resposta = input("""
Você deseja jogar termo?
[s] - sim
[n] - não
> """)
    if resposta.strip().lower() == "s":
        palavra = random.choice(palavras).strip().upper()
        print("""Regras:
    Você tem 6 chances para descobrir a palavra
    A palavra tem 5 letras
    A resposta pode ter acento, mas digite sem acento
    
    """)
        chance = 0
        tentativa = ""
        while tentativa != palavra and chance < 6 and tentativa != "0":
            tentativa = input("Tentativa: ").strip().upper()

            if len(tentativa) != 5:
                 print("A palavra deve ter 5 letras.")
                 continue
            
            chance = chance + 1

            validacao = list(tentativa)

            quadradinhos = obter_dicas(tentativa, palavra)


        if tentativa == palavra:
            pontuacao = pontuacao + 1
            print(f"""--------- Parabéns! Você acertou a palavra! ---------
Pontuação: {pontuacao}""")
        else:
            print(f"""Fim de jogo! A palavra correta era: {palavra}"
Pontuação: {pontuacao}""")
    elif resposta.strip().lower() == "n":
        print(f"""Pontuação final: {pontuacao}
Encerrando o jogo...""")
        break
    else:
        print("Digite uma opção válida")