from flask import render_template, request, redirect, session, flash
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime

from models.usuario_model import *

# 🔒 Decorator
def login_required(f):
    def wrapper(*args, **kwargs):
        if 'user_id' not in session:
            return redirect('/login')
        return f(*args, **kwargs)
    wrapper.__name__ = f.__name__
    return wrapper


def login():
    if request.method == 'POST':
        email = request.form['email']
        senha = request.form['senha']

        user = buscar_usuario(email)

        if not user:
            flash("Usuário ou senha inválidos")
            return redirect('/login')

        if not user['ativo']:
            flash("Usuário bloqueado")
            return redirect('/login')

        # ⏰ Regra de horário (08h às 18h)
        hora = datetime.now().hour
        if hora < 8 or hora > 18:
            flash("Login permitido apenas entre 08h e 18h")
            return redirect('/login')

        if not check_password_hash(user['senha'], senha):
            tentativas = user['tentativas_login'] + 1
            atualizar_tentativas(user['id'], tentativas)

            if tentativas >= 3:
                desativar_usuario(user['id'])
                flash("Usuário bloqueado")
            else:
                flash("Usuário ou senha inválidos")

            return redirect('/login')

        # ✅ Login OK
        session['user_id'] = user['id']

        # 👤 Primeiro acesso
        if user['ultimo_login'] is None:
            return redirect('/primeiro-acesso')

        atualizar_login(user['id'])
        flash("Login realizado com sucesso")
        return redirect('/dashboard')

    return render_template('login.html')


@login_required
def dashboard():
    return render_template('dashboard.html')


@login_required
def primeiro_acesso():
    if request.method == 'POST':
        senha = request.form['senha']
        hash_senha = generate_password_hash(senha)

        atualizar_senha(session['user_id'], hash_senha)

        flash("Senha atualizada com sucesso")
        return redirect('/dashboard')

    return render_template('primeiro_acesso.html')


def logout():
    session.clear()
    flash("Logout realizado com sucesso")
    return redirect('/login')