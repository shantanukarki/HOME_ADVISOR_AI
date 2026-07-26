import sqlite3
import csv
import json
import tempfile

from config import Config

DB_PATH = Config.DATABASE_PATH


class ExportService:

    @staticmethod
    def get_predictions(user_id):

        conn = sqlite3.connect(DB_PATH)
        conn.row_factory = sqlite3.Row

        cursor = conn.cursor()

        cursor.execute("""

        SELECT *

        FROM predictions

        WHERE user_id=?

        ORDER BY id DESC

        """,(user_id,))

        rows = cursor.fetchall()

        conn.close()

        return [dict(x) for x in rows]
    

    @staticmethod
    def export_csv(user_id):

        data = ExportService.get_predictions(user_id)

        temp = tempfile.NamedTemporaryFile(
            delete=False,
            suffix=".csv",
            mode="w",
            newline=""
        )

        writer = csv.DictWriter(
            temp,
            fieldnames=data[0].keys()
        )

        writer.writeheader()

        writer.writerows(data)

        temp.close()

        return temp.name