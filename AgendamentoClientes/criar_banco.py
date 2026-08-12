import sqlite3

#ABRE (OU CRIA) o a=banco de dados
conexao = sqlite3.connect('banco.db')

#CRIA O CURSO
cursor = conexao.cursor()

#CRIAR A TABELA
cursor.execute(
    """
    CREATE TABLE IF NOT EXISTS agendamentos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    telefone TEXT NOT NULL,
    servico TEXT NOT NULL,
    data TEXT NOT NULL,
    horario TEXT NOT NULL
    )
    """

)

#SALVA AS ALTERAÇOES
conexao.commit()

#FECHA A CONEXAO
conexao.close()

print('Banco criado com sucesso!')
