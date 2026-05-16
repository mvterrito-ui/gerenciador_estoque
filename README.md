# gerenciador_estoque📦 Sistema de Gestão de Estoque em Python

Este projeto é um sistema simples de gerenciamento de estoque desenvolvido em Python, com foco em lógica de programação, estruturas de dados e controle de fluxo.

📌 Objetivo

Simular um sistema básico de controle de estoque, permitindo ao usuário:

Visualizar produtos cadastrados
Registrar entrada de produtos
Registrar saída de produtos
Encerrar o sistema
⚙️ Funcionalidades

✔ Visualização do estoque atual
✔ Atualização de quantidade (entrada de produtos)
✔ Redução de estoque (saída de produtos)
✔ Validação de produtos inexistentes
✔ Controle de estoque insuficiente
✔ Menu interativo em loop contínuo (while True)

🧠 Estrutura do sistema

O sistema utiliza:

Lista de dicionários para armazenar os produtos
Cada produto contém:
nome (string)
quantidade (int)
preco (float)

Exemplo:

{
    "nome": "Mouse",
    "quantidade": 10,
    "preco": 80.0
}

▶️ Como executar o projeto
Pré-requisitos
Python 3 instalado
Execução

No terminal, execute:

python gerenciador_estoque.py

🧭 Menu do sistema

O sistema apresenta as seguintes opções:

1 - Visualizar estoque
2 - Entrada de produto
3 - Saída de produto
4 - Sair
🔄 Regras de negócio
Produtos inexistentes não podem ser atualizados
Saída de estoque não pode ultrapassar a quantidade disponível
O sistema permanece em execução até o usuário escolher sair

🧩 Conceitos aplicados
Estruturas de repetição (while True)
Estruturas condicionais (if / elif / else)
Listas e dicionários
Funções auxiliares
Entrada de dados com input()
Conversão de tipos (int)

📂 Estrutura do projeto
gerenciador_estoque.py
README.md

👨‍💻 Autor

Projeto acadêmico desenvolvido para prática de lógica de programação em Python.