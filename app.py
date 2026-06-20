import sqlite3
import getpass
import os

print('Sistem Login')

DB = "users.db"

def table():
    with sqlite3.connect(DB) as conn:
        cur = conn.cursor()
        cur.execute("""
       CREATE TABLE IF NOT EXISTS users(
       id INTEGER PRIMARY KEY AUTOINCREMENT,
       username TEXT UNIQUE NOT NULL,
       password TEXT NOT NULL,
       )
       """)


def main():
    while True:
        print("\nMENU")
        print("1. Login")
        print("2. Register")
        print("3. Keluar")
        pilihan = input('Pilih menu :')

        if pilihan == '1':
            print("\nLogin")
            username = input("Masukkan Username :")
            password = getpass.getpass('password :')
            confirm = getpass.getpass('confirm password :')

            if confirm != password:
                print('password tidak sama')
                continue
            else:
                print('Login sukses')
                break
        
        elif pilihan == '2':
            print("\nRegister")
            username = input("Masukkan Username :")
            password = getpass.getpass('password :')
            confirm = getpass.getpass('confirm password :')

            if password != confirm:
                print('password tidak sama')
                continue
            else:
                print('Register sukses')
                break

        
        elif pilihan == '3':
            print("Keluar")
            break
        else:
            print("Tidak valid")

    
if __name__ == '__main__':
    main()