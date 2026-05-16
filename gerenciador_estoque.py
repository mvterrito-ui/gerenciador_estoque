"""
Sistema simples de gestão de estoque em Python.
Utiliza estruturas de dados, laço while e condicionais.
"""

# Estrutura inicial do estoque (lista de dicionários)
# Escolha por lista de dicionários permite múltiplos produtos com atributos organizados
estoque = [
    {"nome": "Teclado", "quantidade": 10, "preco": 120.0},
    {"nome": "Mouse", "quantidade": 15, "preco": 80.0},
    {"nome": "Monitor", "quantidade": 5, "preco": 900.0}
]


def encontrar_produto(nome):
    """
    Procura um produto no estoque pelo nome.
    """
    for produto in estoque:
        if produto["nome"].lower() == nome.lower():
            return produto
    return None


while True:
    print("\n===== MENU ESTOQUE =====")
    print("1 - Visualizar estoque")
    print("2 - Entrada de produto")
    print("3 - Saída de produto")
    print("4 - Sair")

    opcao = input("Escolha uma opção: ")

    # =========================
    # OPÇÃO 1 - VISUALIZAR
    # =========================
    if opcao == "1":
        print("\n--- ESTOQUE ATUAL ---")
        for produto in estoque:
            print(f"Produto: {produto['nome']}")
            print(f"Quantidade: {produto['quantidade']}")
            print(f"Preço: R$ {produto['preco']:.2f}")
            print("-------------------")

    # =========================
    # OPÇÃO 2 - ENTRADA
    # =========================
    elif opcao == "2":
        nome = input("Nome do produto: ")
        quantidade = int(input("Quantidade a adicionar: "))

        produto = encontrar_produto(nome)

        if produto:
            produto["quantidade"] += quantidade
            print("Estoque atualizado com sucesso!")
        else:
            print("Produto não encontrado.")

    # =========================
    # OPÇÃO 3 - SAÍDA
    # =========================
    elif opcao == "3":
        nome = input("Nome do produto: ")
        quantidade = int(input("Quantidade a remover: "))

        produto = encontrar_produto(nome)

        if produto:
            if produto["quantidade"] >= quantidade:
                produto["quantidade"] -= quantidade
                print("Saída registrada com sucesso!")
            else:
                print("Estoque insuficiente.")
        else:
            print("Produto não encontrado.")

    # =========================
    # OPÇÃO 4 - SAIR
    # =========================
    elif opcao == "4":
        print("Encerrando sistema...")
        break

    # =========================
    # OPÇÃO INVÁLIDA
    # =========================
    else:
        print("Opção inválida. Tente novamente.")