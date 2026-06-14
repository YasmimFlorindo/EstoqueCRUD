import sqlite3

conn = sqlite3.connect('estoque1.db')
cursor = conn.cursor()

cursor.execute('''
CREATE TABLE IF NOT EXISTS produtos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    qtd INTEGER NOT NULL,
    preco REAL NOT NULL
)
''')
conn.commit()

def inserirProduto(nome, qtd, preco):
    print('='*30)
    cursor.execute('''
    INSERT INTO produtos (nome, qtd, preco)
    VALUES (?, ?, ?)
    ''', (nome, qtd, preco))
    conn.commit()
    print('O produto foi adicionado com sucesso!')

def listarProduto():
    cursor.execute('SELECT * FROM produtos')
    produtos = cursor.fetchall()

    print('='*30)
    for p in produtos:
        print(f'ID: {p[0]} | Nome: {p[1]} | Quantidade: {p[2]} | Preço: R${p[3]:.2f}')

def atualizarProduto(id, nome, qtd, preco):
    cursor.execute('''
    UPDATE produtos SET nome = ?, qtd = ?, preco = ?
    WHERE id = ?
    ''', (nome, qtd, preco, id))
    conn.commit()
    print('O produto foi atualizado com sucesso!')

def deletarProduto(id):
    cursor.execute("DELETE FROM produtos WHERE id = ?", (id,))
    conn.commit()
    print("O produto foi deletado com sucesso!")


def menu():
    while True:
        print('='*30)
        print('SISTEMA DE ESTOQUE')
        print('='*30)
        print('1 - Inserir Produto')
        print('2 - Listar Produtos')
        print('3 - Atualizar Produtos')
        print('4 - Deletar Produto')
        print('5 - Sair')

        opcao = input('Escolha uma opção: ')

        if opcao == '1':
            nome = input('Nome do produto: ')
            qtd = int(input('Quantidade: '))
            preco = float(input('Preco: '))
            inserirProduto(nome, qtd, preco)
        elif opcao == '2':
            listarProduto()
        elif opcao == '3':
            id = int(input("ID do produto: "))
            nome = input("Novo nome: ")
            qtd = int(input("Nova quantidade: "))
            preco = float(input("Novo preço: "))
            atualizarProduto(id, nome, qtd, preco)
        elif opcao == "4":
            id = int(input("ID do produto: "))
            deletarProduto(id)
        elif opcao == "5":
            print("Finalizando...")
            break
        else:
            print("Opção inválida!")

menu()
conn.close()