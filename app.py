from flask import Flask, render_template, request
import sqlite3

app = Flask(__name__)

# cria o banco se não existir
def criar_banco():
    conn = sqlite3.connect("dados.db")
    cur = conn.cursor()
    cur.execute("CREATE TABLE IF NOT EXISTS pessoas (nome TEXT)")
    conn.commit()
    conn.close()

criar_banco()

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/salvar", methods=["POST"])
def salvar():
    dados = request.get_json()
    nome = dados["nome"]

    conn = sqlite3.connect("dados.db")
    cur = conn.cursor()
    cur.execute("INSERT INTO pessoas VALUES (?)", (nome,))
    conn.commit()
    conn.close()

    return "Nome salvo com sucesso!"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
