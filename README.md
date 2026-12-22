# 📦 Sistema de Estoque em Python

Sistema de gerenciamento de estoque desenvolvido em Python, utilizando SQLite para armazenamento dos dados. O projeto permite cadastrar, listar, atualizar e excluir produtos por meio de um menu interativo no terminal.

## 🚀 Funcionalidades

- **Cadastrar produtos:** registra nome, quantidade e preço.
- **Listar produtos:** exibe todos os produtos cadastrados, incluindo seus IDs.
- **Atualizar produtos:** permite modificar as informações de um produto existente.
- **Excluir produtos:** remove um produto do banco de dados pelo seu ID.
- **Armazenamento persistente:** utiliza SQLite para salvar os dados mesmo após o encerramento do programa.

## 🛠️ Tecnologias utilizadas

- Python
- SQLite
- sqlite3

## 📂 Estrutura do projeto

```text
EstoqueCRUD/
│
├── estoque.py
├── estoque1.db
└── README.md
```

O arquivo `estoque1.db` é criado automaticamente quando o programa é executado pela primeira vez.

## ⚙️ Como executar

**1. Clone o repositório:**

```bash
git clone https://github.com/YasmimFlorindo/EstoqueCRUD.git
```

**2. Entre na pasta do projeto:**

```bash
cd EstoqueCRUD
```

**3. Execute o programa:**

```bash
python estoque.py
```

Não é necessário instalar bibliotecas externas, pois o projeto utiliza recursos nativos do Python.

## 💻 Exemplo de utilização

```text
==============================
       SISTEMA DE ESTOQUE
==============================
1 - Inserir Produto
2 - Listar Produtos
3 - Atualizar Produtos
4 - Deletar Produto
5 - Sair
```

## 🎯 Objetivo do projeto

Praticar conceitos fundamentais de Python e banco de dados relacionais, desenvolvendo um sistema funcional de gerenciamento de estoque.

Conceitos trabalhados:

- Operações CRUD (Create, Read, Update e Delete).
- Consultas SQL.
- Integração entre Python e SQLite.
- Funções e estruturas de repetição.
- Persistência de dados.

## 👩‍💻 Autora

Desenvolvido por **Yasmim Florindo**.

[GitHub](https://github.com/YasmimFlorindo)
