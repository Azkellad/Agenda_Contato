from flask import Flask, request, jsonify, render_template
import psycopg
from psycopg.rows import dict_row
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

DB_config = {
    "host": os.getenv("DB_HOST"),
    "port": os.getenv("DB_PORT"),
    "dbname": os.getenv("DB_NAME"),
    "user": os.getenv("DB_USER"),
    "password": os.getenv("DB_PASSWORD")
}

def get_conn():
    conn = psycopg.connect(row_factory=dict_row, **DB_config)
    return conn

def init_db():
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("""
                CREATE TABLE IF NOT EXISTS contatos(
                    id SERIAL PRIMARY KEY,
                    nome TEXT NOT NULL,
                    telefone TEXT,
                    email TEXT
                )
            """)
    conn.commit()
    cur.close()
    conn.close()

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/contatos", methods=["POST"])
def criar_contato():
    dados=request.get_json()
    nome = (dados.get("nome") or "").strip()  
    telefone =(dados.get("telefone") or "").strip()
    email=(dados.get("email") or "").strip()

    if not nome:
        return jsonify({"erro":"CAMPO 'NOME' É OBRIGATORIO."}), 400
    if not telefone and not email:
        return jsonify({"erro":"ALGUM MEIO DE CONTATO DEVE ESTÁ PREENCHIDO"}), 400
    conn = get_conn()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO contatos(nome, telefone, email) VALUES (%s, %s, %s) RETURNING id",(nome, telefone, email),
    )
    novo_id = cur.fetchone()["id"]
    conn.commit()
    cur.close()
    conn.close()
    return jsonify ({"id": novo_id, "nome":nome, "telefone":telefone, "email":email}),200

@app.route("/contatos", methods=["GET"])
def listar():
    termo = request.args.get("q","").strip()
    conn = get_conn()
    cur = conn.cursor()
    if termo:
        cs = f"%{termo}%"
        cur.execute(
            "SELECT * FROM contatos WHERE nome ILIKE %s OR telefone ILIKE %s OR email ILIKE %s ORDER BY nome",
            (cs,cs,cs),
        )
    else:
        cur.execute(
            "SELECT * FROM contatos ORDER BY nome"
                    )
    linhas = cur.fetchall()
    cur.close()
    conn.close()
    return jsonify([dict(linha) for linha in linhas])

@app.route("/contatos/<int:contato_id>", methods=["GET"])
def buscar(contato_id):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("SELECT * FROM contatos WHERE id = %s", (contato_id,))
    linha = cur.fetchone()
    cur.close()
    conn.close()
    if linha is None:
        return jsonify({"erro":"CONTATO NÃO ENCONTRADO"}), 404
    return jsonify(dict(linha))

@app.route("/contatos/<int:contato_id>", methods=["PUT"])
def atualizar(contato_id):
    dados = request.get_json()
    nome = (dados.get("nome") or "").strip()
    telefone = (dados.get("telefone") or "").strip()
    email = (dados.get("email") or "").strip()

    if not nome:
        return jsonify({"erro":"CAMPO 'NOME' É OBRIGATORIO."}), 400

    conn = get_conn()
    cur = conn.cursor()
    cur.execute("SELECT id FROM contatos WHERE id = %s", (contato_id,))
    if cur.fetchone() is None:
        cur.close()
        conn.close()
        return jsonify({"erro":"CONTATO NÃO ENCONTRADO."}), 404

    cur.execute(
        "UPDATE contatos SET nome = %s, telefone = %s, email = %s WHERE id = %s",(nome, telefone, email, contato_id))
    conn.commit()
    cur.close()
    conn.close()
    return jsonify({"id": contato_id, "nome":nome, "telefone":telefone,"email":email})

@app.route("/contatos/<int:contato_id>", methods=["DELETE"])
def apagar_contato(contato_id):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("SELECT id FROM contatos WHERE id = %s", (contato_id,))
    if cur.fetchone() is None:
        cur.close()
        conn.close()
        return jsonify({"erro":"CONTATO NÃO ENCONTRADO"}), 404
    cur.execute("DELETE FROM contatos WHERE id = %s", (contato_id,))
    conn.commit()
    cur.close()
    conn.close()
    return jsonify({"mensagem":"CONTATO APAGADO COM SUCESSO"})

if __name__=='__main__':
    init_db()
    app.run(debug=True, port=5000)