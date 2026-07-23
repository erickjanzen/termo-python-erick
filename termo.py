import random


with open ('palavras.txt', 'r', encoding='utf-8') as arquivo:
        palavras = arquivo.read().splitlines()

# read() lê as palavras que estao no arquivo e transformam em uma string
# splitlines() divide cada string em uma lista que deixa cada elemento em uma linha separada

def obter_dicas(tentativa, palavra_secreta):
    resultado_quadrados = ""
    for i in range(5):
        if tentativa[i] == palavra_secreta[i]:
            resultado_quadrados += "🟩"
        else: 
            resultado_quadrados += "⬛"
    print(resultado_quadrados) 
    return resultado_quadrados


for palavra in palavras:
    palavra = palavra.strip().upper() 
    resposta = input("""
Você deseja jogar termo?
[y] - sim
[n] - não
> """)
    if resposta == "y":
        print("""Regras:
    Você tem 6 chances para descobrir a palavra
    A palavra tem 5 letras
    A resposta pode contar acento, mas digite sem acento
    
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
            print(f"""Letras digitadas: {validacao}
Chances: {6 - chance}\n""")
        if tentativa == palavra:
            print("--------- Parabéns! Você acertou a palavra! ---------")
        else:
            print(f"Fim de jogo! A palavra correta era: {palavra}")
    else:
        print("Encerrando o jogo...")
        break