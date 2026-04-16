from flask import Flask, redirect # Importamos o redirect aqui
# Importamos as funções específicas do seu arquivo de controle
from controllers.auth_controller import login, dashboard, primeiro_acesso, logout

app = Flask(__name__)
app.secret_key = "segredo_super"

# --- Rotas ---

# Rota Raiz: Redireciona automaticamente para o login
@app.route('/')
def index():
    return redirect('/login')

# Login: Aceita GET para ver a página e POST para enviar os dados
app.add_url_rule('/login', view_func=login, methods=['GET', 'POST'])

# Dashboard: Geralmente apenas GET para visualizar
app.add_url_rule('/dashboard', view_func=dashboard)

# Primeiro Acesso: Cadastro inicial
app.add_url_rule('/primeiro-acesso', view_func=primeiro_acesso, methods=['GET', 'POST'])

# Logout: Para encerrar a sessão
app.add_url_rule('/logout', view_func=logout)

if __name__ == "__main__":
    # Rodando em modo debug para facilitar a identificação de erros
    app.run(debug=True)