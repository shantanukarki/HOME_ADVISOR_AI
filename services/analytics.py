import sqlite3
from datetime import datetime, timedelta
from config import Config

DB_PATH = Config.DATABASE_PATH

class AnalyticsEngine:

    @staticmethod
    def _execute_scalar(query, params=()):
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()

        cursor.execute(query, params)
        value = cursor.fetchone()[0]

        conn.close()

        return value if value is not None else 0

    @staticmethod
    def dashboard_summary():

        today = datetime.now().date()
        week_start = today - timedelta(days=7)
        month_start = today.replace(day=1)

        return {

            "average_price":
                round(
                    AnalyticsEngine._execute_scalar(
                        "SELECT AVG(predicted_price) FROM predictions"
                    ), 2
                ),

            "highest_price":
                round(
                    AnalyticsEngine._execute_scalar(
                        "SELECT MAX(predicted_price) FROM predictions"
                    ), 2
                ),

            "lowest_price":
                round(
                    AnalyticsEngine._execute_scalar(
                        "SELECT MIN(predicted_price) FROM predictions"
                    ), 2
                ),

            "average_confidence":
                round(
                    AnalyticsEngine._execute_scalar(
                        "SELECT AVG(confidence) FROM predictions"
                    ), 2
                ),

            "total_predictions":
                AnalyticsEngine._execute_scalar(
                    "SELECT COUNT(*) FROM predictions"
                ),

            "today_predictions":
                AnalyticsEngine._execute_scalar(
                    """
                    SELECT COUNT(*)
                    FROM predictions
                    WHERE DATE(created_at)=DATE(?)
                    """,
                    (today,)
                ),

            "week_predictions":
                AnalyticsEngine._execute_scalar(
                    """
                    SELECT COUNT(*)
                    FROM predictions
                    WHERE DATE(created_at)>=DATE(?)
                    """,
                    (week_start,)
                ),

            "month_predictions":
                AnalyticsEngine._execute_scalar(
                    """
                    SELECT COUNT(*)
                    FROM predictions
                    WHERE DATE(created_at)>=DATE(?)
                    """,
                    (month_start,)
                )

        }

    @staticmethod
    def price_history():

        conn = sqlite3.connect(DB_PATH)
        conn.row_factory = sqlite3.Row

        cursor = conn.cursor()

        cursor.execute("""

            SELECT
                DATE(created_at) as date,
                predicted_price

            FROM predictions

            ORDER BY created_at

        """)

        rows = cursor.fetchall()

        conn.close()

        return [dict(row) for row in rows]

    @staticmethod
    def confidence_distribution():

        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()

        cursor.execute("""

            SELECT confidence
            FROM predictions

        """)

        rows = cursor.fetchall()

        conn.close()

        distribution = {

            "90-100":0,
            "80-90":0,
            "70-80":0,
            "<70":0

        }

        for row in rows:

            confidence = row[0]

            if confidence >= 90:

                distribution["90-100"] += 1

            elif confidence >= 80:

                distribution["80-90"] += 1

            elif confidence >= 70:

                distribution["70-80"] += 1

            else:

                distribution["<70"] += 1

        return distribution