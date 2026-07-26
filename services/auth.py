import sqlite3
from werkzeug.security import generate_password_hash, check_password_hash
from config import Config

class AuthService:

    DB = Config.DATABASE_PATH

    @staticmethod
    def initialize():

        conn = sqlite3.connect(AuthService.DB)
        cur = conn.cursor()

        cur.execute("""
        CREATE TABLE IF NOT EXISTS users(

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            name TEXT NOT NULL,

            email TEXT UNIQUE NOT NULL,

            password TEXT NOT NULL,

            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP

        )
        """)

        conn.commit()
        conn.close()

    @staticmethod
    def register(name, email, password):

        conn = sqlite3.connect(AuthService.DB)
        cur = conn.cursor()

        hashed = generate_password_hash(password)

        try:

            cur.execute(
                """
                INSERT INTO users(name,email,password)
                VALUES(?,?,?)
                """,
                (name, email, hashed)
            )

            conn.commit()

            return True

        except sqlite3.IntegrityError:
            return False

        except Exception as e:

            print(e)

            raise

        finally:

            conn.close()

    @staticmethod
    def login(email, password):

        conn = sqlite3.connect(AuthService.DB)
        cur = conn.cursor()

        cur.execute(
            """
            SELECT id,name,email,password
            FROM users
            WHERE email=?
            """,
            (email,)
        )

        user = cur.fetchone()

        print("User from database:", user)

        conn.close()

        if user:
            print("Password entered:", password)
            print("Stored hash:", user[3])
            print("Password matches:", check_password_hash(user[3], password))

        if user and check_password_hash(user[3], password):

            return {

                "id": user[0],

                "name": user[1],

                "email": user[2]

            }

        return None