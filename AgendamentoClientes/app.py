from flask import Flask, render_template, request, redirect, flash
from models import (
    salvar_agendamento,
    init_db,
    lista_agendamentos,
    buscar_agendamento,
    atualizar_agendamento,
    excluir_agendamento,
    verificar_horario
)


app = Flask(__name__)
app.secret_key = "chave-desenvolvimento"
init_db()  # Garante que o banco e a tabela existam

@app.route("/")
def inicio():
    return render_template("index.html")

@app.route("/agendar", methods=["GET", "POST"])
def agendar():

    if request.method == "POST":

        nome = request.form["nome"]
        telefone = request.form["telefone"]
        servico = request.form["servico"]
        data =request.form["data"]
        horario = request.form["horario"]

        # Verifica se algum campo está vazio
        if not nome or not telefone or not servico or not data or not horario:
            return "Todos os campos são obrigatórios!"

        # Verifica se o horário já está ocupado
        if verificar_horario(data, horario):
            flash("Esse horário já está ocupado", "erro")
            return render_template("agendar.html")

        salvar_agendamento(
            nome,
            telefone,
            servico,
            data,
            horario
        )

        flash("Agendamento realizado com sucesso!", "sucesso")

        print(f"""
        Novo agendamento

        Nome: {nome}
        Telefone: {telefone}
        Serviço: {servico}
        Data: {data}
        Horário: {horario}
        """)

    return render_template("agendar.html")

@app.route("/agendamentos")
def agendamento():

    lista = lista_agendamentos()

    return render_template(
        "agendamentos.html",
        agendamentos = lista
    )

@app.route("/editar/<int:id>", methods=["GET", "POST"])
def editar(id):

    agendamento = buscar_agendamento(id)

    print("AGENDAMENTO: ", agendamento)

    if agendamento is None:
        return "Agendamento não encontrado", 404

    if request.method == "POST":

        nome = request.form["nome"]
        telefone = request.form["telefone"]
        servico = request.form["servico"]
        data =request.form["data"]
        horario = request.form["horario"]

        atualizar_agendamento(
            id,
            nome,
            telefone,
            servico,
            data,
            horario
        )

        flash("Agendamento atualizado com sucesso!", "sucesso")
        return redirect("/agendamentos")

    return render_template(
        "editar.html",
        agendamento = agendamento
    )

@app.route("/excluir/<int:id>")
def excluir(id):

    excluir_agendamento(id)

    return redirect("/agendamentos")

if __name__ == "__main__":
    app.run(debug=True)