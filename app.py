import sqlite3
import getpass
# pyrefly: ignore [missing-import]
import bcrypt
import os
import re

print('Sistem Login')

DB = "users.db"

def table():
    with sqlite3.connect(DB) as conn:
        cur = conn.cursor()
        cur.execute("""
       CREATE TABLE IF NOT EXISTS users(
       id INTEGER PRIMARY KEY AUTOINCREMENT,
       email TEXT UNIQUE NOT NULL,
       password_hash TEXT NOT NULL
       )
       """)

# validasi input
def is_valid_email(email: str)-> bool:
    pattern = r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$"
    return re.match (pattern, email) is not None

def is_valid_password(password: str)-> tuple [bool, str]:
    if len(password) < 8:
        return False, "Password minimal 8 karakter"
    if not any(c.isupper() for c in password):
        return False, "Password harus mengandung huruf kapital"
    if not any(c.isdigit()for c in password):
        return False, "password harus mengandung angka"
    return True, ""

# hashing password
def hash_password(plain_password :str)-> bytes:
    password_bytes = plain_password.encode('utf-8')
    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(password_bytes, salt)
    return hashed

def verify_password(plain_password: str, stored_hash: bytes) ->bool:
    password_bytes = plain_password.encode('utf-8')
    return bcrypt.checkpw(password_bytes, stored_hash)

    
# registrasi
def register(email: str, password:str) ->dict:
    # validasi email
    if not is_valid_email(email):
        return {'success': False, 'message':'email tidak valid.'}
    # validasi password
    is_valid, msg = is_valid_password(password)
    if not is_valid:
        return{'success': False, 'message':msg}

    password_hash = hash_password(password)

    try:
        with sqlite3.connect(DB) as conn:
           conn.execute(
            "INSERT INTO users(email, password_hash) VALUES (?, ?)", (email.lower(), password_hash)
           )
           return{'success':True, 'message': f'register berhasil, selamat datang {email}'}

    except sqlite3.IntegrityError:
        # email sudah terdaftar = err
        return {'success': False, 'message': 'Email sudah terdaftar.'}

# login
def login(email: str, password: str)-> dict:
    with sqlite3.connect(DB) as conn:
        row = conn.execute('SELECT id, email, password_hash FROM users WHERE email= ?', (email.lower(),)).fetchone()

        if row is None:
            return{'success':False, 'message': 'Email atau password tidak terdaftar!'}

        user_id, user_email, stored_hash = row

        if verify_password(password, stored_hash):
            return{
                'success': True,
                'message': f'Login berhasil, Halo {user_email}',
                'users'  :{'id':user_id, 'email':user_email }
            }
        
        else:
            return{'success': False, 'message': 'email atau password salah'}


def clear():
    os.system("cls" if os.name == 'nt' else 'clear')


def main():
    table()
    while True:
        print("\nMENU")
        print("1. Login")
        print("2. Register")
        print("3. Keluar")
        pilihan = input('Pilih menu :')

        if pilihan == '1':
            print("\nLogin")
            email = input("Masukkan Email :")
            password = getpass.getpass('Password :')

            result = login(email, password)
            print(result['message'])
            if result['success']:
                break
        
        elif pilihan == '2':
            print("\nRegister")
            email = input("Masukkan Email :")
            password = getpass.getpass('Password :')
            confirm = getpass.getpass('Confirm Password :')

            if password != confirm:
                print('Password tidak sama')
                continue

            result = register(email, password)
            print(result['message'])
            if result['success']:
                break

        elif pilihan == '3':
            print("Keluar")
            break
        else:
            print("Tidak valid")

    
if __name__ == '__main__':
    main()