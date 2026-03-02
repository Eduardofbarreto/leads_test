from flask import Flask, render_template, request, jsonify
import mysql.connector
from mysql.connector import Error

app = Flask(__name__)

# CONFIGURAÇÕES: Banco leads_social com sua senha definida
db_config = {
    'host': 'localhost',
    'user': 'root',       
    'password': '12345678',       
    'database': 'leads_social' 
}

def get_db_connection():
    """Estabelece a conexão com o banco MySQL leads_social"""
    return mysql.connector.connect(**db_config)

# --- ROTAS DE NAVEGAÇÃO (PÁGINAS) ---

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/contato')
def contato():
    return render_template('contato.html')

@app.route('/servicos')
def servicos():
    return render_template('servicos.html')

@app.route('/admin')
def admin():
    return render_template('admin.html')

# --- ROTAS DE API (PROCESSAMENTO DE DADOS) ---

@app.route('/api/enviar-mensagem', methods=['POST'])
def api_contato():
    """Processa o formulário de contato simples"""
    try:
        data = request.get_json()
        conn = get_db_connection()
        cursor = conn.cursor()
        
        sql = "INSERT INTO mensagens_contato (nome, email, mensagem) VALUES (%s, %s, %s)"
        values = (data['nome'], data['email'], data['mensagem'])
        
        cursor.execute(sql, values)
        conn.commit()
        
        cursor.close()
        conn.close()
        return jsonify({'status': 'sucesso', 'mensagem': 'Mensagem enviada com sucesso!'})
    except Error as e:
        return jsonify({'status': 'erro', 'mensagem': str(e)}), 400

@app.route('/api/cadastrar-servico', methods=['POST'])
def api_servico():
    """Processa o cadastro dinâmico das faculdades"""
    try:
        data = request.get_json()
        conn = get_db_connection()
        cursor = conn.cursor()
        
        sql = """
            INSERT INTO solicitacoes_analise 
            (nome_solicitante, cargo, uf, cidade, faculdade_nome, whatsapp, estimativa_bolsas) 
            VALUES (%s, %s, %s, %s, %s, %s, %s)
        """
        values = (
            data['nome'], 
            data['cargo'], 
            data['uf'], 
            data['cidade'], 
            data['faculdade'], 
            data.get('whatsapp', ''), 
            data.get('qtd_bolsas', 0)
        )
        
        cursor.execute(sql, values)
        conn.commit()
        
        cursor.close()
        conn.close()
        return jsonify({'status': 'sucesso', 'mensagem': 'Solicitação registrada com sucesso!'})
    except Error as e:
        return jsonify({'status': 'erro', 'mensagem': str(e)}), 400

@app.route('/api/listar-servicos')
def api_listar_servicos():
    """Retorna as últimas solicitações para a tabela pública em /servicos"""
    try:
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT faculdade_nome, cidade, uf, nome_solicitante, estimativa_bolsas FROM solicitacoes_analise ORDER BY data_cadastro DESC LIMIT 10")
        dados = cursor.fetchall()
        cursor.close()
        conn.close()
        return jsonify(dados)
    except Error as e:
        return jsonify({'status': 'erro', 'mensagem': str(e)}), 400

@app.route('/api/admin/dados')
def api_admin_dados():
    """Retorna todos os dados para o Painel Administrativo"""
    try:
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        
        cursor.execute("SELECT * FROM mensagens_contato ORDER BY data_envio DESC")
        mensagens = cursor.fetchall()
        
        cursor.execute("SELECT * FROM solicitacoes_analise ORDER BY data_cadastro DESC")
        solicitacoes = cursor.fetchall()
        
        cursor.close()
        conn.close()
        return jsonify({'status': 'sucesso', 'mensagens': mensagens, 'solicitacoes': solicitacoes})
    except Error as e:
        return jsonify({'status': 'erro', 'mensagem': str(e)}), 400

if __name__ == '__main__':
    app.run(debug=True, port=5000)