from config import get_db

def buscar_usuario(email):
    conn = get_db()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM usuarios WHERE email = %s", (email,))
    user = cursor.fetchone()
    cursor.close()
    conn.close()
    return user

def atualizar_tentativas(user_id, tentativas):
    conn = get_db()
    cursor = conn.cursor()
    # A ordem aqui deve ser tentativas primeiro, depois id
    cursor.execute(
        "UPDATE usuarios SET tentativas_login = %s WHERE id = %s",
        (tentativas, user_id)
    )
    conn.commit()
    cursor.close() # Boa prática fechar o cursor também
    conn.close()

def desativar_usuario(user_id):
    conn = get_db()
    cursor = conn.cursor()
    # Adicionada a vírgula depois de user_id
    cursor.execute(
        "UPDATE usuarios SET ativo = FALSE WHERE id = %s",
        (user_id,) 
    )
    conn.commit()
    cursor.close()
    conn.close()

def atualizar_login(user_id):
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute(
        "UPDATE usuarios SET ultimo_login = NOW(), tentativas_login = 0 WHERE id = %s",
        (user_id,)
    )
    conn.commit()
    cursor.close()
    conn.close()

def atualizar_senha(user_id, nova_senha):
    conn = get_db()
    cursor = conn.cursor()
    # Inverti a ordem aqui para bater com o seu SQL (senha primeiro, depois id)
    cursor.execute(
        "UPDATE usuarios SET senha = %s, ultimo_login = NOW() WHERE id = %s",
        (nova_senha, user_id)
    )
    conn.commit()
    cursor.close()
    conn.close()