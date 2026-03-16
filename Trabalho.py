import os 
import random
import time 
import math


def exibir_nome_do_programa():
    print("""
█████╗ ██████╗ ██╗██╗   ██╗██╗███╗   ██╗██╗  ██╗███████╗
██╔══██╗██╔══██╗██║██║   ██║██║████╗  ██║██║  ██║██╔════╝
███████║██║  ██║██║██║   ██║██║██╔██╗ ██║███████║█████╗  
██╔══██║██║  ██║██║╚██╗ ██╔╝██║██║╚██╗██║██╔══██║██╔══╝  
██║  ██║██████╔╝██║ ╚████╔╝ ██║██║ ╚████║██║  ██║███████╗
╚═╝  ╚═╝╚═════╝ ╚═╝  ╚═══╝  ╚═╝╚═╝  ╚═══╝╚═╝  ╚═╝╚══════╝
          
    """)
    print("Se deseja iniciar o jogo, Digite (iniciar)\n")
    print("Se deseja sair do jogo, Digite (Sair)\n")


def parabens():
    print("""
██████╗  █████╗ ██████╗  █████╗ ██████╗ ███████╗███╗   ██╗███████╗
██╔══██╗██╔══██╗██╔══██╗██╔══██╗██╔══██╗██╔════╝████╗  ██║██╔════╝
██████╔╝███████║██████╔╝███████║██████╔╝█████╗  ██╔██╗ ██║███████╗
██╔═══╝ ██╔══██║██╔══██╗██╔══██║██╔══██╗██╔══╝  ██║╚██╗██║╚════██║
██║     ██║  ██║██║  ██║██║  ██║██████╔╝███████╗██║ ╚████║███████║
╚═╝     ╚═╝  ╚═╝╚═╝  ╚═╝╚═╝  ╚═╝╚═════╝ ╚══════╝╚═╝  ╚═══╝╚══════╝
          """)
    
def validar_resposta():
    while True:
        resposta = input("\nDigite a letra da resposta (A/B/C/D): ").upper()

        if resposta in ["A", "B", "C", "D"]:
            return resposta
        else:
            print("Digite apenas A, B, C ou D.")

def validar_dica():
    while True:
        dica = input("\nVocê precisa de uma dica? (s/n): ").lower()
        if dica in ["s", "n"]:
            return dica
        print("Digite apenas 's' para sim ou 'n' para não.")

def validar_menu():
    while True:
        m = input("Digite 'iniciar' ou 'sair': ").lower()
        if m in ["iniciar", "sair"]:
            return m
        print("Digite apenas 'iniciar' ou 'sair'!")

def validar_nivel():
    while True:
        n = input("Escolha o nível (1-Fácil / 2-Médio / 3-Difícil): ")
        if n in ["1", "2", "3"]:
            return int(n)
        print("Digite apenas 1, 2 ou 3!")

def finalizar_programa():
    os.system("cls")
    print("""
███████╗██╗███╗   ██╗ █████╗ ██╗     ██╗███████╗ █████╗ ██████╗  ██████╗ 
██╔════╝██║████╗  ██║██╔══██╗██║     ██║╚══███╔╝██╔══██╗██╔══██╗██╔═══██╗
█████╗  ██║██╔██╗ ██║███████║██║     ██║  ███╔╝ ███████║██║  ██║██║   ██║
██╔══╝  ██║██║╚██╗██║██╔══██║██║     ██║ ███╔╝  ██╔══██║██║  ██║██║   ██║
██║     ██║██║ ╚████║██║  ██║███████╗██║███████╗██║  ██║██████╔╝╚██████╔╝
╚═╝     ╚═╝╚═╝  ╚═══╝╚═╝  ╚═╝╚══════╝╚═╝╚══════╝╚═╝  ╚═╝╚═════╝  ╚═════╝
""")
def tempo(inicio):
    fim = time.time()
    total = fim - inicio
    total = math.ceil(total)
    print(f"\nTempo total: {total} segundos")


def limpar():
    os.system("cls")

def perguntas_faceis():
    perguntas = [
        {
            "pergunta": "O que é Python?",
            "opcoes": [
                "A) Um sistema operacional",
                "B) Uma linguagem de programação",
                "C) Um banco de dados",
                "D) Um navegador"
            ],
            "resposta": "B"
        },
        {
            "pergunta": "Como imprimir 'Olá, mundo!' em Python?",
            "opcoes": [
                "A) echo('Olá, mundo!')",
                "B) console.log('Olá, mundo!')",
                "C) print('Olá, mundo!')",
                "D) show('Olá, mundo!')"
            ],
            "resposta": "C"
        },
        {
            "pergunta": "Qual função recebe entrada do usuário?",
            "opcoes": [
                "A) scan()",
                "B) read()",
                "C) input()",
                "D) enter()"
            ],
            "resposta": "C"
        },
        {
            "pergunta": "Como criar uma variável chamada idade com valor 18?",
            "opcoes": [
                "A) int idade = 18",
                "B) idade = 18",
                "C) var idade := 18",
                "D) idade := 18"
            ],
            "resposta": "B"
        },
        {
            "pergunta": "Qual estrutura pode guardar vários valores?",
            "opcoes": [
                "A) Lista",
                "B) Texto",
                "C) Float",
                "D) Booleano"
            ],
            "resposta": "A"
        },
        {
            "pergunta": "Como fazer um comentário em Python?",
            "opcoes": [
                "A) // comentário",
                "B) # comentário",
                "C) /* comentário */",
                "D) -- comentário"
            ],
            "resposta": "B"
        },
        {
            "pergunta": "Qual operador faz soma?",
            "opcoes": [
                "A) -",
                "B) *",
                "C) +",
                "D) /"
            ],
            "resposta": "C"
        },
        {
            "pergunta": "Qual função mostra o tipo de uma variável?",
            "opcoes": [
                "A) type()",
                "B) typeof()",
                "C) vartype()",
                "D) class()"
            ],
            "resposta": "A"
        },
        {
            "pergunta": "Como criar uma lista com 1, 2 e 3?",
            "opcoes": [
                "A) (1,2,3)",
                "B) {1,2,3}",
                "C) [1,2,3]",
                "D) <1,2,3>"
            ],
            "resposta": "C"
        },
        {
            "pergunta": "Qual estrutura é usada para repetição em Python?",
            "opcoes": [
                "A) if",
                "B) for",
                "C) def",
                "D) class"
            ],
            "resposta": "B"
        }
    ]

    certo = 0
    errado = 0
    random.shuffle(perguntas)
    limpar()
    inicio = time.time()
    for pergunta in perguntas:

        print("\n" + pergunta["pergunta"])
        for opcao in pergunta["opcoes"]:
            print(opcao)

        resposta_usuario = input("\nDigite a letra da resposta: ").upper()
        
        if resposta_usuario == pergunta["resposta"]:
            limpar()
            print("✅ Resposta correta!")
            certo += 1
        else:
            limpar()
            print(f"❌ Resposta errada! A resposta correta é {pergunta['resposta']}.")
            errado += 1
    if certo >= 7:
        tempo(inicio)
        parabens()
        input("Digite qualquer tecla para iniciar o nivel Superior. ")
        perguntas_medias()
    else:
        tempo(inicio)
        print(f"Não foi dessa vez, você acerto apenas {certo} perguntas, mas tudo bem")
        input("Digite qualquer tecla para reiniciar seu teste. ")
        perguntas_faceis()
def perguntas_medias():
    perguntas = [
            {
            "pergunta": "Qual a diferença entre = e == em Python?",
            "opcoes": [
                "A) = compara valores",
                "B) == cria variáveis",
                "C) = atribui valor e == compara",
                "D) Não há diferença"
                ],
            "resposta": "C",
            "dica": "Um deles serve para guardar valores e o outro para comparar."
    },
            {
            "pergunta": "Para que serve a função len()?",
            "opcoes": [
                "A) Somar números",
                "B) Medir tamanho de um objeto",
                "C) Converter texto",
                "D) Criar lista"
            ],
            "resposta": "B",
            "dica": "Essa função é usada para descobrir quantos elementos existem dentro de algo como listas ou textos."
        },
        {
            "pergunta": "Como percorrer uma lista chamada numeros?",
            "opcoes": [
                "A) for i in numeros:",
                "B) loop numeros",
                "C) foreach numeros",
                "D) repeat numeros"
            ],
            "resposta": "A",
            "dica": "Essa função é usada para descobrir quantos elementos existem dentro de algo como listas ou textos."
        },
        {
            "pergunta": "O que o método .append() faz?",
            "opcoes": [
                "A) Remove item da lista",
                "B) Adiciona item no final da lista",
                "C) Ordena lista",
                "D) Copia lista"
            ],
            "resposta": "B",
            "dica": "Em Python usamos a palavra 'for' junto com 'in' para percorrer elementos."
        },
        {
            "pergunta": "O que o comando break faz em um loop?",
            "opcoes": [
                "A) Reinicia o loop",
                "B) Pula uma repetição",
                "C) Encerra o loop",
                "D) Duplica o loop"
            ],
            "resposta": "C",
            "dica": "Esse comando faz o loop parar imediatamente."
        },
        {
            "pergunta": "O que é uma função em Python?",
            "opcoes": [
                "A) Um tipo de variável",
                "B) Um bloco de código reutilizável",
                "C) Um tipo de loop",
                "D) Um operador"
            ],
            "resposta": "B",
            "dica": "É um bloco de código que pode ser reutilizado várias vezes."
        },
        {
            "pergunta": "Qual palavra-chave define uma função?",
            "opcoes": [
                "A) function",
                "B) def",
                "C) create",
                "D) func"
            ],
            "resposta": "B",
            "dica": "Todas as funções em Python começam com uma palavra de três letras."
        },
        {
            "pergunta": "O que é um dicionário em Python?",
            "opcoes": [
                "A) Lista de números",
                "B) Estrutura de chave e valor",
                "C) Tipo de string",
                "D) Tipo de loop"
            ],
            "resposta": "B",
            "dica": "Essa estrutura guarda dados usando chave e valor."
        },
        {
            "pergunta": "Como acessar o valor da chave 'nome' em pessoa?",
            "opcoes": [
                "A) pessoa.nome",
                "B) pessoa(nome)",
                "C) pessoa['nome']",
                "D) pessoa->nome"
            ],
            "resposta": "C",
            "dica": "Em dicionários usamos colchetes [] para acessar valores."
        },
        {
            "pergunta": "O que significa importar um módulo em Python?",
            "opcoes": [
                "A) Apagar código",
                "B) Usar código de outra biblioteca ou arquivo",
                "C) Converter código",
                "D) Criar variável global"
            ],
            "resposta": "B",
            "dica": "Serve para usar bibliotecas ou códigos externos no programa."

        }
    ]

    certo = 0
    errado = 0
    random.shuffle(perguntas)
    limpar()
    inicio = time.time()

    for pergunta in perguntas:

        print("\n" + pergunta["pergunta"])
        for opcao in pergunta["opcoes"]:
            print(opcao)

        dica = validar_dica()

        if dica == "s":
            print(f"💡 Dica: {pergunta['dica']}")

        resposta_usuario = validar_resposta()

        if resposta_usuario == pergunta["resposta"]:
            limpar()
            print("✅ Resposta correta!")
            certo += 1
        else:
            limpar()
            print(f"❌ Resposta errada! A resposta correta é {pergunta['resposta']}.")
            
            errado += 1
    if certo >= 7:
        os.system("cls")
        tempo(inicio)
        parabens()
        input("Digite qualquer tecla para ir ao nivel Dificil. ")
        perguntas_dificeis()
    elif certo >= 4:
        os.system("cls")
        tempo(inicio)
        print(f"Parabens você acertou {certo} perguntas, mas infelizmente não foi possivel passar para o nivel superior. \n")
        input("Digite qualquer tecla reiniciar. ")
        perguntas_medias()
    else:
        tempo(inicio)
        print(f"Infelizmente você acertou somente {certo} questoes, então tente novamente no nivel Mais facil. ")
        input("Digite qualquer tecla para iniciar. ")
        perguntas_faceis()
def perguntas_dificeis():
    perguntas = [
        {
            "pergunta": "Qual palavra-chave é usada para criar uma classe em Python?",
            "opcoes": [
                "A) class",
                "B) def",
                "C) create",
                "D) struct"
            ],
            "resposta": "A",
            "dica": "Programação orientada a objetos usa essa palavra para criar modelos de objetos."
        },
        {
            "pergunta": "Qual estrutura de dados não permite valores duplicados?",
            "opcoes": [
                "A) Lista",
                "B) Tupla",
                "C) Set",
                "D) String"
            ],
            "resposta": "C",
            "dica": "Essa estrutura funciona como um conjunto matemático."
        },
        {
            "pergunta": "Qual palavra é usada para definir uma função em Python?",
            "opcoes": [
                "A) function",
                "B) def",
                "C) func",
                "D) create"
            ],
            "resposta": "B",
            "dica": "Essa palavra envia um valor de volta quando a função termina."
        },
        {
            "pergunta": "Qual palavra-chave retorna um valor de uma função?",
            "opcoes": [
                "A) send",
                "B) return",
                "C) output",
                "D) yield"
            ],
            "resposta": "B",
            "dica": "Essa palavra envia um valor de volta quando a função termina."
        },
        {
            "pergunta": "Qual destas estruturas usa pares de chave e valor?",
            "opcoes": [
                "A) Lista",
                "B) Dicionário",
                "C) Tupla",
                "D) Set"
            ],
            "resposta": "B",
            "dica": "Essa estrutura é muito usada para guardar dados como nome, idade, etc."
        },
        {
            "pergunta": "Qual método adiciona um elemento no final de uma lista?",
            "opcoes": [
                "A) add()",
                "B) push()",
                "C) append()",
                "D) insert_end()"
            ],
            "resposta": "C",
            "dica": "É o mesmo método perguntado no nível médio."
        },
        {
            "pergunta": "Qual operador é usado para verificar igualdade em Python?",
            "opcoes": [
                "A) =",
                "B) ==",
                "C) ===",
                "D) :="
            ],
            "resposta": "B",
            "dica": "Para comparar valores usamos dois sinais de igual."
        },
        {
            "pergunta": "Qual função mostra o tamanho de uma lista?",
            "opcoes": [
                "A) size()",
                "B) count()",
                "C) len()",
                "D) length()"
            ],
            "resposta": "C",
            "dica": "Essa função conta quantos elementos existem dentro de algo."
        },
        {
            "pergunta": "Qual estrutura é usada para repetir um bloco de código várias vezes?",
            "opcoes": [
                "A) if",
                "B) class",
                "C) for",
                "D) import"
            ],
            "resposta": "C",
            "dica": "Essa estrutura cria loops em Python."
        },
        {
            "pergunta": "Qual palavra-chave é usada para importar bibliotecas em Python?",
            "opcoes": [
                "A) include",
                "B) using",
                "C) import",
                "D) load"
            ],
            "resposta": "C",
            "dica": "Essa palavra permite usar códigos de bibliotecas externas."
        }
    ]

    certo = 0
    errado = 0

    random.shuffle(perguntas)
    limpar()
    inicio = time.time()

    for pergunta in perguntas:

        print("\n" + pergunta["pergunta"])
        for opcao in pergunta["opcoes"]:
            print(opcao)

        dica = validar_dica()

        if dica == "s":
            print(f"💡 Dica: {pergunta['dica']}")

        resposta_usuario = validar_resposta()

        if resposta_usuario == pergunta["resposta"]:
            limpar()
            print("✅ Resposta correta!")
            certo += 1
        else:
            limpar()
            print(f"❌ Resposta errada! A resposta correta é {pergunta['resposta']}.")
            errado += 1

    if certo >= 7:
        limpar()
        parabens()
        print("\nParabens você zerou nosso jogo!! \n")
        input("Digite qualquer tecla para finalizar o programa. ")
        finalizar_programa()
def programa_iniciar():
    limpar()

    print("\nSe deseja iniciar no modo facil, Digite (1)")
    print("\nSe deseja iniciar no modo medio, Digite (2)")
    print("\nSe deseja iniciar no modo dificil, Digite (3)")

    while True:
        niveis = input("\nDigite o nivel das perguntas desejadas (1,2,3): ")

        if niveis in ["1", "2", "3"]:
            niveis = int(niveis)
            break
        else:
            print("Digite apenas 1, 2 ou 3.")

    if niveis == 1:
        perguntas_faceis()
    elif niveis == 2:
        perguntas_medias()
    elif niveis == 3:
        perguntas_dificeis()


def rodar_programa():
    escolha = validar_menu()
    if escolha == "iniciar":
        programa_iniciar()
    else:
        finalizar_programa()


def main():
    os.system("cls")
    exibir_nome_do_programa()
    rodar_programa()


if __name__ == "__main__":
    main()