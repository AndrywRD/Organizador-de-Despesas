import datetime

import json

caminho_arquivo = "dados_despesa.json"

nomes_exibicao = {
    "nome": "Nome da despesa",
    "valor_despesa": "Valor (R$)",
    "concluido": "Pago ou Não",
    "historico": "Histórico"
}


def carregar_dados():
    try:
        with open(caminho_arquivo, "r", encoding="utf-8") as despesa_arquivo:
            dados = json.load(despesa_arquivo)
            return dados["lista_nome"], dados["lista"]
    except FileNotFoundError:
        return [], []


def salvar_dados(lista_nome, lista):
    dados = {
        "lista_nome": lista_nome,
        "lista": lista
    }

    for despesa in dados["lista"]:
        novo_historico = []
        for registro in despesa["historico"]:
            data, nome, valor, status = registro
            if isinstance(data, datetime.datetime):
                data = data.strftime("%Y-%m-%d %H:%M:%S")
            novo_historico.append([data, nome, valor, status])
        despesa["historico"] = novo_historico

    with open(caminho_arquivo, "w", encoding="utf-8") as despesa_arquivo:
        json.dump(dados, despesa_arquivo, indent=4, ensure_ascii=False)


def tratamento_inteiro(mensagem, erro="Erro: Digite um número valido."):
    while True:
        try:
            return int(input(mensagem))
        except ValueError:
            print(erro)


def tratamento_valor(mensagem, erro="Erro: Digite um valor valido."):
    while True:
        try:
            return float(input(mensagem))
        except ValueError:
            print(erro)


def tratamento_positivo(mensagem):
    while True:
        valor = tratamento_inteiro(mensagem)
        if valor > 0:
            return valor
        else:
            print("Erro: o valor deve ser maior que zero.")


def tratamento_valor_positivo(mensagem):
    while True:
        valor = tratamento_valor(mensagem)
        if valor > 0:
            return valor
        else:
            print("Erro: o valor deve ser maior que zero.")


def tratamento_texto(lista, mensagem):
    while True:
        despesa = input(mensagem).upper()
        if despesa in lista:
            return despesa
        print("Erro: essa lista não existe, digite uma válida.")


def menu_principal():
    print("--------------------------------\nOrganizador de Despesas do Andryw\n--------------------------------"
          "\nMenu de Opções: \n1-Adicionar Lista(s) \n2-Acessar Lista(s) \n3-Remover Lista(s) \n4-Sair da Operação")


def menu_despesas():
    print("--------------------------------\nLista das Despesas\n--------------------------------"
          "\nMenu de Opções: \n1-Adicionar Despesa \n2-Remover Despesa \n3-Acessar Despesas \n4-Sair da Operação \n5-Atualizar Despesa")


def remover_despesas(lista, lista_nome):
    if not lista:
        print("Não possui despesa")
        return

    print("Despesas: ")
    for despesa in lista:
        print("-", despesa["nome"])

    nomes_despesas = [despesa["nome"] for despesa in lista]
    remover = tratamento_texto(nomes_despesas, "Digite o nome da despesa que deseja remover: ")

    for despesa in lista:
        if despesa["nome"] == remover:
            lista.remove(despesa)
            salvar_dados(lista_nome, lista)
            break

    salvar_dados(lista_nome, lista)
    print("Sua Despesa foi Removida com sucesso!")


def adicionar_lista(lista_nome, lista):
    numero_projetos = tratamento_positivo("Digite a quantidade de lista para adicionar: ")

    for i in range(numero_projetos):
        lista_nome.append(input(f"Digite o nome da Lista {i + 1}: "))
        print(f"Lista adicionada com sucesso!")

    salvar_dados(lista_nome, lista)

    print("Suas Listas:")
    for nome in lista_nome:
        print("-", nome)


def adicionar_despesas(lista, lista_nome):
    nome_despesa = input("Digite o nome da Despesa: ").upper()
    concluido_despesa = input("Digite 1 se está Pago, ou 0 se está Atrasado: ")
    concluido_despesa = True if concluido_despesa == "1" else False
    valor_despesa = tratamento_valor_positivo("Digite o valor da Despesa em R$: ")

    despesa = {
        "nome": nome_despesa,
        "concluido": concluido_despesa,
        "valor_despesa": valor_despesa,
        "historico": []
    }

    lista.append(despesa)
    salvar_dados(lista_nome, lista)
    print(f"Despesa {nome_despesa} adicionada com sucesso!")


def acessar_lista(lista_nome):
    if not lista_nome:
        print("Você ainda não possui uma lista criada.")
        return None

    print("Suas listas disponíveis: ")
    contador = 1
    for nome in lista_nome:
        print(f"{contador}. {nome}")
        contador += 1

    nome_lista_escolhida = input("Deseja acessar qual lista? ").strip()
    if nome_lista_escolhida not in lista_nome:
        print("Erro: Essa lista não existe.")
        return None

    return nome_lista_escolhida


def atualizar_despesa(lista, lista_nome):
    if not lista:
        print("Não há despesas para atualizar.")
        return

    print("Despesas Cadastradas: ")
    for i, despesa in enumerate(lista):
        print(f"{i + 1}. {despesa['nome']}")

    update = input("Digite o nome da despesa que deseja atualizar: ").upper()

    if not update not in lista:
        print("Erro: Essa lista não existe. ")
        return

    for despesa in lista:
        if despesa['nome'] == update:
            print(f"\nEditando despesa: {despesa['nome']}")
            novo_nome = input("Digite o novo nome da despesa: ").upper()

            novo_valor = tratamento_valor_positivo("Digite o novo valor da despesa: R$ ")

            novo_status = input("Digite 1 se está pago, ou 0 se está atrasado: ")

            novo_status = True if novo_status == "1" else False

            data_mudanca = datetime.datetime.now()
            entrada_atualizacao = (data_mudanca, novo_nome, novo_valor, novo_status)
            despesa["historico"].append(entrada_atualizacao)

            despesa["nome"] = novo_nome
            despesa["valor_despesa"] = novo_valor
            despesa["concluido"] = novo_status

            salvar_dados(lista_nome, lista)
            print(f"Despesa '{update}' atualizada com sucesso!")
            return

    print("Despesa não encontrada.")


def acessar_despesas(lista):
    if not lista:
        print("Você ainda não adicionou nenhuma despesa.")
        return
    else:
        for despesa in lista:
            print("Suas Despesas: ")
            for chave, valor in nomes_exibicao.items():
                print(f"{valor}: {despesa[chave]}")


def mostrar_despesas(lista):
    print("Despesas Cadastradas: ")
    for i, despesa in enumerate(lista):
        print(f"{i + 1}. {despesa['nome']}")


def remover_lista(lista_nome, lista):
    for nome in lista_nome:
        print("Listas de despesas: ")
        print("-", nome)
        remover = input("Digite o nome da Lista que deseja remover: ").upper()
        if remover in lista_nome:
            lista_nome.remove(remover)
            salvar_dados(lista_nome, lista)
            print("Essa Lista foi removida com sucesso!")


def organizador_despesas():
    lista_nome, lista = carregar_dados()

    while True:
        menu_principal()
        opcao = input("Digite uma opção do Menu: ").strip()

        if opcao == "1":
            adicionar_lista(lista_nome, lista)

        elif opcao == "2":
            lista_escolhida = acessar_lista(lista_nome)

            if lista_escolhida is None:
                continue

            menu_despesas()
            while True:
                opcao2 = input("Digite uma opção do Menu: ").strip()
                if opcao2 == "1":
                    adicionar_despesas(lista, lista_nome)

                elif opcao2 == "2":
                    mostrar_despesas(lista)
                    remover_despesas(lista, lista_nome)

                elif opcao2 == "3":
                    acessar_despesas(lista)

                elif opcao2 == "4":
                    print("Saindo das despesas...")
                    break

                elif opcao2 == "5":
                    atualizar_despesa(lista, lista_nome )

        elif opcao == "3":
            remover_lista(lista_nome, lista)

        elif opcao == "4":
            print("Saindo do Organizador de Despesas, Até logo!")
            salvar_dados(lista_nome, lista)
            break


organizador_despesas()