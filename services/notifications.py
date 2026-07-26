import sqlite3
from config import Config

DB_PATH = Config.DATABASE_PATH


class NotificationService:

    @staticmethod
    def notify(user_id, title, message):

        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()

        cursor.execute("""

        INSERT INTO notifications(

            user_id,

            title,

            message

        )

        VALUES(?,?,?)

        """,(user_id,title,message))

        conn.commit()
        conn.close()


    @staticmethod
    def all(user_id):

        conn=sqlite3.connect(DB_PATH)
        conn.row_factory=sqlite3.Row

        cursor=conn.cursor()

        cursor.execute("""

        SELECT *

        FROM notifications

        WHERE user_id=?

        ORDER BY id DESC

        """,(user_id,))

        rows=cursor.fetchall()

        conn.close()

        return [dict(x) for x in rows]