from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

# --- CONFIGURAÇÃO DE CONEXÃO ALINHADA ---
# Usuário: root | Senha: 12345678 | Host: 127.0.0.1 | Banco: leads_social
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+mysqlconnector://root:12345678@127.0.0.1/leads_social'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# --- MODELO DA TABELA (MAPEAMENTO ORM) ---
# Alinhado com o script SQL: id, nome_instituicao, responsavel, email_corporativo, whatsapp, demanda
class Faculdade(db.Model):
    __tablename__ = 'faculdades'
    id = db.Column(db.Integer, primary_key=True)
    nome_instituicao = db.Column(db.String(255), nullable=False)
    responsavel = db.Column(db.String(255), nullable=False)
    email_corporativo = db.Column(db.String(255), nullable=False)
    whatsapp = db.Column(db.String(20))
    demanda = db.Column(db.String(50))

# Rota Principal (Carrega o formulário)
@app.route('/')
def index():
    return render_template('index.html')

# Rota de Processamento (Recebe o POST do formulário)
@app.route('/processa', methods=['POST'])
def processa():
    try:
        # Captura os dados usando os names definidos no HTML
        novo_registro = Faculdade(
            nome_instituicao=request.form.get('instituicao'),
            responsavel=request.form.get('responsavel'),
            email_corporativo=request.form.get('email'),
            whatsapp=request.form.get('whatsapp'),
            demanda=request.form.get('demanda')
        )
        
        db.session.add(novo_registro)
        db.session.commit()
        
        return "<h1>✅ Sucesso!</h1><p>Dados salvos no banco leads_social.</p><a href='/'>Voltar</a>"
    
    except Exception as e:
        # Exibe o erro detalhado caso a conexão falhe
        return f"<h1>❌ Erro ao salvar:</h1><p>{str(e)}</p>"

if __name__ == '__main__':
    # Cria a tabela automaticamente se ela não existir no banco
    with app.app_context():
        db.create_all()
    
    # Roda o servidor na porta 8000
    app.run(debug=True, port=8000)