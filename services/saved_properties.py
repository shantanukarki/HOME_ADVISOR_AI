import sqlite3
from config import Config

DB_PATH = Config.DATABASE_PATH


class SavedPropertyService:

    @staticmethod
    def save(user_id, prediction_id):

        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()

        cursor.execute("""
        INSERT INTO saved_properties
        (user_id,prediction_id)
        VALUES(?,?)
        """,(user_id,prediction_id))

        conn.commit()
        conn.close()


    @staticmethod
    def all(user_id):

        conn = sqlite3.connect(DB_PATH)
        conn.row_factory = sqlite3.Row

        cursor = conn.cursor()

        cursor.execute("""

        SELECT

            p.*

        FROM predictions p

        JOIN saved_properties s

        ON p.id=s.prediction_id

        WHERE s.user_id=?

        ORDER BY s.id DESC

        """,(user_id,))

        rows=cursor.fetchall()

        conn.close()

        return [dict(x) for x in rows]


    @staticmethod
    def delete(saved_id):

        conn=sqlite3.connect(DB_PATH)

        cursor=conn.cursor()

        cursor.execute("""

        DELETE FROM saved_properties

        WHERE id=?

        """,(saved_id,))

        conn.commit()

        conn.close()