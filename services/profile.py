import sqlite3
from config import Config

DB_PATH = Config.DATABASE_PATH


class ProfileService:

    @staticmethod
    def get_profile(user_id):

        conn = sqlite3.connect(DB_PATH)
        conn.row_factory = sqlite3.Row

        cursor = conn.cursor()

        cursor.execute("""

        SELECT

            u.id,
            u.name,
            u.email,
            u.created_at,

            COUNT(p.id) AS predictions,

            AVG(p.predicted_price) AS average_price,

            AVG(p.confidence) AS average_confidence

        FROM users u

        LEFT JOIN predictions p

        ON u.id=p.user_id

        WHERE u.id=?

        GROUP BY u.id

        """,(user_id,))

        row=cursor.fetchone()

        conn.close()

        return dict(row)