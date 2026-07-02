import json
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

def carregar_livros():
    try:
        with open("Flask-API/arquivos/biblioteca.json", "r", encoding="utf-8") as arquivo:
            return json.load(arquivo)
    except FileNotFoundError:
        return []

def salvar_livros(livros):
    with open("Flask-API/arquivos/biblioteca.json", "w", encoding="utf-8") as arquivo:
        json.dump(livros, arquivo, indent=4, ensure_ascii=False)

@app.route("/")
def index():
    dados_livros = carregar_livros()
    return render_template("index.html", livros=dados_livros)

@app.route("/novo", methods=["GET", "POST"])
def novo_livro():
    if request.method == "POST":
        livros = carregar_livros()
        novo = {
            "titulo": request.form.get("titulo"),
            "autor": request.form.get("autor"),
            "editora": request.form.get("editora"),
            "genero": request.form.get("genero"),
            "isbn": request.form.get("isbn"),
            "localizacao": request.form.get("localizacao"),
            "paginas": int(request.form.get("paginas") or 0),
            "status": request.form.get("status"),
            "ano_publicacao": int(request.form.get("ano_publicacao") or 0)
        }
        
        livros.append(novo)
        salvar_livros(livros)
        return redirect(url_for("index"))
        
    return render_template("formulario.html", livro=None)

@app.route("/editar/<isbn>", methods=["GET", "POST"])
def editar_livro(isbn):
    livros = carregar_livros()
    livro = next((l for l in livros if l.get("isbn") == isbn), None)
    
    if not livro:
        return "Livro não encontrado", 404
        
    if request.method == "POST":
        livro["titulo"] = request.form.get("titulo")
        livro["autor"] = request.form.get("autor")
        livro["editora"] = request.form.get("editora")
        livro["genero"] = request.form.get("genero")
        livro["localizacao"] = request.form.get("localizacao")
        livro["paginas"] = int(request.form.get("paginas") or 0)
        livro["status"] = request.form.get("status")
        livro["ano_publicacao"] = int(request.form.get("ano_publicacao") or 0)
        
        salvar_livros(livros)
        return redirect(url_for("index"))
        
    return render_template("formulario.html", livro=livro)

@app.route("/deletar/<isbn>", methods=["POST"])
def deletar_livro(isbn):
    livros = carregar_livros()
    livros_filtrados = [l for l in livros if l.get("isbn") != isbn]
    salvar_livros(livros_filtrados)
    return redirect(url_for("index"))

if __name__ == "__main__":
    app.run(debug=True)
