import bcrypt
import sqlite3
import os
from datetime import datetime

DB_PATH = os.path.join(os.path.dirname(__file__), 'users.db')

def get_db_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def hash_password(password):
    return bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')

def verify_password(stored_hash, password):
    return bcrypt.checkpw(password.encode('utf-8'), stored_hash.encode('utf-8'))

def get_user(login):
    conn = get_db_connection()
    user = conn.execute('SELECT * FROM users WHERE login = ?', (login.lower(),)).fetchone()
    conn.close()
    return user

def create_user(login, password, email=None):
    hashed = hash_password(password)
    conn = get_db_connection()
    try:
        conn.execute('INSERT INTO users (login, hash, email, created_at) VALUES (?, ?, ?, ?)',
                     (login.lower(), hashed, email, datetime.now()))
        conn.commit()
        return True
    except sqlite3.IntegrityError:
        return False  # Usuário já existe
    finally:
        conn.close()

def update_user_password(login, new_password):
    hashed = hash_password(new_password)
    conn = get_db_connection()
    conn.execute('UPDATE users SET hash = ? WHERE login = ?', (hashed, login.lower()))
    conn.commit()
    conn.close()

def delete_user(login):
    conn = get_db_connection()
    conn.execute('DELETE FROM users WHERE login = ?', (login.lower(),))
    conn.commit()
    conn.close()

def list_users():
    conn = get_db_connection()
    users = conn.execute('SELECT login, email, created_at FROM users').fetchall()
    conn.close()
    return users
def init_db():
    
    conn = get_db_connection()
    # Cria a tabela caso ela não exista no Render
    conn.execute('''
        CREATE TABLE IF NOT EXISTS users (
            login TEXT PRIMARY KEY,
            hash TEXT NOT NULL,
            email TEXT,
            created_at TIMESTAMP
        )
    ''')
    conn.commit()
    conn.close()