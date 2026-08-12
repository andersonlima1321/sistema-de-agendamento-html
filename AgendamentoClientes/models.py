import sqlite3

def conectar_banco():
    return sqlite3.connect("database.db")

def init_db():
    # CRIA A TABELA AGENDAMENTO CASO ELA AINDA NÃO EXISTA
    conexao = conectar_banco()
    cursor = conexao.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS agendamentos (
    id INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    telefone TEXT NOT NULL,
    servico TEXT NOT NULL,
    data TEXT NOT NULL,
    horario TEXT NOT NULL
    )
    """)
    conexao.commit()
    conexao.close()

def salvar_agendamento(nome, telefone, servico, data, horario):
    """
    Salva um novo agendamento no banco de dados.
    """

    # Abre a conexão
    conexao = conectar_banco()

    # Cria o cursor
    cursor = conexao.cursor()

    # Executa o comando SQL
    cursor.execute("""
        INSERT INTO agendamentos
        (nome, telefone, servico, data, horario)

        VALUES (?, ?, ?, ?, ?)
    """, (nome, telefone, servico, data, horario))

    # Salva as alterações
    conexao.commit()

    # Fecha a conexão
    conexao.close()

def lista_agendamentos():
    conexao = conectar_banco()
    cursor = conexao.cursor()

    cursor.execute("""
                   select id, nome, telefone, servico, data, horario
                   FROM agendamentos
                   ORDER BY data, horario
                   """)

    agentadamentos = cursor.fetchall()
    conexao.close()

    return agentadamentos

def buscar_agendamento(id):
    conexao = conectar_banco()
    cursor = conexao.cursor()

    cursor.execute("""
    SELECT id, nome, telefone, servico, data, horario
    FROM agendamentos
    WHERE id = ?
    """,(id,))

    agendamentos = cursor.fetchone()

    conexao.close()

    return agendamentos

def atualizar_agendamento(id, nome,telefone, servico, data, horario):
    conexao = conectar_banco()
    cursor = conexao.cursor()

    cursor.execute("""
                   UPDATE agendamentos
                   SET nome = ?,
                   telefone = ?,
                   servico = ?,
                   data = ?,
                   horario = ?
                   WHERE id = ?
                   """,(nome,telefone,servico,data,horario,id))

    conexao.commit()
    conexao.close()

def verificar_horario(data, horario):
    conexao = conectar_banco()
    cursor = conexao.cursor()

    cursor.execute("""
    SELECT id
    FROM agendamentos
    WHERE data = ? AND horario = ?
    """, (data, horario))

    agendamento = cursor.fetchall()

    conexao.close()

    return agendamento

def excluir_agendamento(id):
    conexao = conectar_banco()
    cursor = conexao.cursor()

    cursor.execute(""" 
    DELETE FROM agendamentos
    where ID = ?
    """, (id,))

    conexao.commit()
    conexao.close()
