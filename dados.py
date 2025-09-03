import json

ARQUIVO = "dados.json"

with open(ARQUIVO, "a+") as arquivo:
    arquivo.seek(0)
    try:
        json.load(arquivo)
    except:
        arquivo.write("[]")

def menu():
    opcao = 0 
    while opcao !=5:
        print("\n1 - Criar uma ideia de jogo")
        print("2 - Listar ideias")
        print("3 - Atualizar ideias")
        print("4 - Deletar ideias")
        print("5 - Sair")
        opcao = int(input("Escolha: "))
        if opcao == 1:
            criar()
        elif opcao == 2:
            listar()
        elif opcao == 3:
            atualizar()
        elif opcao == 4:
            deletar()
        elif opcao == 5:
            break

def criar():
    nome = input("Nome do Jogo: ")
    genero = input("Gênero: ")
    idade_minima = input("Idade mínima: ")
    historia_resumida = input("História resumida: ")

    dados = carregar()
    dados.append({"nome do Jogo": nome, "Gênero": genero, "Idade mínima": idade_minima, "telefone": historia_resumida})
    salvar(dados)
    print("Salvo!")


def listar():
    dados = carregar()
    for p in dados:
        print(p)


def atualizar():
    nome = input("Ideia de jogo para atualizar: ")
    dados = carregar()
    for linha in dados:
        if linha["Nome do Jogo"] == nome:
            linha["genero"] = input("Novo Gênero: ")
            linha["idade_minima"] = input("Nova Idade mínima: ")
            linha["historia_resumida"] = input("Novo História resumida: ")
            salvar(dados)
            print("Atualizado!")
            return
    print("Nome não encontrado.")



def deletar():
    nome = input("Nome do jogo para deletar: ")
    dados = carregar()
    for linha in dados:
        if linha["Nome do Jogo"] == nome:
            dados.remove(linha)
            salvar(dados)
            print("\n\n ❌ Deletado! \n\n")
            return
    print("Nome não encontrado.")


def carregar():
    with open(ARQUIVO, "r") as arquivo:
        return json.load(arquivo)
    

def salvar(dados):
    with open(ARQUIVO, "w") as arquivo:
        json.dump(dados, arquivo)




menu()

