import sqlite3
from config import Config

DB_PATH = Config.DATABASE_PATH


class PredictionService:

    @staticmethod
    def get(prediction_id, user_id):

        conn = sqlite3.connect(DB_PATH)
        conn.row_factory = sqlite3.Row

        cursor = conn.cursor()

        cursor.execute("""

        SELECT *

        FROM predictions

        WHERE id=?

        AND user_id=?

        """,(prediction_id,user_id))

        row = cursor.fetchone()

        conn.close()

        if row:

            return dict(row)

        return None