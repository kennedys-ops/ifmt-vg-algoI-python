
import json
import os

arquivo = "contatos.json"

def carregar_contatos():
    if os.path.exists(arquivo):
        with open(arquivo, "r", encoding="utf-8") as f:
            return json.load(f)
    return []

def salvar_contatos():
    with open(arquivo, "w", encoding="utf-8") as f:
        json.dump(contatos, f, indent=4, ensure_ascii=False)

contatos = carregar_contatos()

def adicionar():
    nome = input("Nome: ")
    telefone = input("Telefone: ")
    email = input("E-mail: ")

    contatos.append({
        "nome": nome,
        "telefone": telefone,
        "email": email
    })

    salvar_contatos()
    print("Contato cadastrado com sucesso!")

def listar():
    if not contatos:
        print("Nenhum contato cadastrado.")
        return

    for i, contato in enumerate(contatos):
        print(f"\n{i + 1}. {contato['nome']}")
        print(f"Telefone: {contato['telefone']}")
        print(f"E-mail: {contato['email']}")

def pesquisar():
    nome = input("Digite o nome para pesquisar: ").lower()

    for contato in contatos:
        if nome in contato["nome"].lower():
            print("\nContato encontrado!")
            print(contato)
            return

    print("Contato não encontrado.")

def editar():
    listar()
    try:
        numero = int(input("\nNúmero do contato para editar: "))
        contato = contatos[numero - 1]

        contato["nome"] = input("Novo nome: ")
        contato["telefone"] = input("Novo telefone: ")
        contato["email"] = input("Novo e-mail: ")

        salvar_contatos()
        print("Contato atualizado!")
    except (ValueError, IndexError):
        print("Número inválido.")

def excluir():
    listar()
    try:
        numero = int(input("\nNúmero do contato para excluir: "))
        contatos.pop(numero - 1)
        salvar_contatos()
        print("Contato excluído!")
    except (ValueError, IndexError):
        print("Número inválido.")

while True:
    print("\n===== LISTA DE CONTATOS =====")
    print("1 - Adicionar contato")
    print("2 - Listar contatos")
    print("3 - Pesquisar contato")
    print("4 - Editar contato")
    print("5 - Excluir contato")
    print("0 - Sair")

    opcao = input("\nEscolha uma opção: ")

    if opcao == "1":
        adicionar()
    elif opcao == "2":
        listar()
    elif opcao == "3":
        pesquisar()
    elif opcao == "4":
        editar()
    elif opcao == "5":
        excluir()
    elif opcao == "0":
        print("Programa encerrado!")
        break
    else:
        print("Opção inválida!")
