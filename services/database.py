import sqlite3
from config import Config

DB_PATH = Config.DATABASE_PATH

def get_connection():
    conn = sqlite3.connect(DB_PATH)

    conn.row_factory = sqlite3.Row

    conn.execute("PRAGMA foreign_keys = ON")

    return conn

class Database:

    @staticmethod
    def initialize():

        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS predictions(

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            user_id INTEGER NOT NULL,

            predicted_price REAL NOT NULL,

            confidence REAL NOT NULL CHECK(confidence >= 0 AND confidence <= 100),

            lower_price REAL NOT NULL,

            upper_price REAL NOT NULL,

            investment_score REAL NOT NULL,

            investment_grade TEXT NOT NULL
                CHECK(investment_grade IN ('A','B','C','D','E')),

            risk_level TEXT NOT NULL
                CHECK(risk_level IN ('LOW','MEDIUM','HIGH')),

            recommendation TEXT NOT NULL,

            market_status TEXT NOT NULL,

            market_average REAL,

            market_difference REAL,

            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

            failed_attempts INTEGER DEFAULT 0,

            locked_until TIMESTAMP,

            FOREIGN KEY(user_id) REFERENCES users(id) ON DELETE CASCADE
    
        )
        """)

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS saved_properties(

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            user_id INTEGER NOT NULL,

            prediction_id INTEGER NOT NULL,

            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

            FOREIGN KEY(user_id) REFERENCES users(id),

            FOREIGN KEY(prediction_id) REFERENCES predictions(id)

        )
        """)

        cursor.execute("""

        CREATE TABLE IF NOT EXISTS activity_log(

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            user_id INTEGER NOT NULL,

            activity TEXT NOT NULL,

            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

            FOREIGN KEY(user_id) REFERENCES users(id)

        )

        """)

        cursor.execute("""

        CREATE TABLE IF NOT EXISTS notifications(

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            user_id INTEGER NOT NULL,

            title TEXT NOT NULL,

            message TEXT NOT NULL,

            is_read INTEGER DEFAULT 0,

            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP

        )

        """)

        cursor.execute("""
        CREATE INDEX IF NOT EXISTS idx_predictions_user
        ON predictions(user_id)
        """)

        cursor.execute("""
        CREATE INDEX IF NOT EXISTS idx_predictions_date
        ON predictions(created_at)
        """)

        cursor.execute("""
        CREATE INDEX IF NOT EXISTS idx_saved_user
        ON saved_properties(user_id)
        """)

        cursor.execute("""
        CREATE INDEX IF NOT EXISTS idx_activity_user
        ON activity_log(user_id)
        """)

        cursor.execute("""
        CREATE INDEX IF NOT EXISTS idx_notification_user
        ON notifications(user_id)
        """)

        conn.commit()
        conn.close()

    @staticmethod
    def save(result, user_id):

        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("""

        INSERT INTO predictions(

            user_id,

            predicted_price,

            confidence,

            lower_price,

            upper_price,

            investment_score,

            investment_grade,

            risk_level,

            recommendation,

            market_status,

            market_average,

            market_difference

        )

        VALUES(?,?,?,?,?,?,?,?,?,?,?,?)

        """,(

            user_id,

            result["predicted_price"],

            result["confidence"],

            result["lower_price"],

            result["upper_price"],

            result["investment_score"],

            result["investment_grade"],

            result["risk"]["level"],

            result["recommendation"]["action"],

            result["market_analysis"]["status"],

            result["market_analysis"]["market_average"],

            result["market_analysis"]["difference"]

        ))

        try:

            conn.commit()

            prediction_id = cursor.lastrowid

            return prediction_id

        except sqlite3.Error:

            conn.rollback()

            raise

        finally:

            conn.close()
    
    @staticmethod
    def recent(user_id, limit=10):

        conn = get_connection()
        conn.row_factory = sqlite3.Row

        cursor = conn.cursor()

        cursor.execute("""
        SELECT *
        FROM predictions
        WHERE user_id = ?
        ORDER BY id DESC
        LIMIT ?
        """, (user_id, limit))

        rows = cursor.fetchall()

        conn.close()

        return [dict(row) for row in rows]