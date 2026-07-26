import sqlite3
from config import Config

DB_PATH = Config.DATABASE_PATH


class ActivityService:

    @staticmethod
    def log(user_id, activity):

        conn = sqlite3.connect(DB_PATH)

        cursor = conn.cursor()

        cursor.execute("""

        INSERT INTO activity_log(

            user_id,

            activity

        )

        VALUES(?,?)

        """,(user_id,activity))

        conn.commit()

        conn.close()


    @staticmethod
    def history(user_id):

        conn = sqlite3.connect(DB_PATH)

        conn.row_factory = sqlite3.Row

        cursor = conn.cursor()

        cursor.execute("""

        SELECT *

        FROM activity_log

        WHERE user_id=?

        ORDER BY id DESC

        LIMIT 50

        """,(user_id,))

        rows = cursor.fetchall()

        conn.close()

        return [dict(x) for x in rows]