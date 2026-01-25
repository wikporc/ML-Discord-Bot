import json
try:
    import psycopg2
    PSYCOPG2_AVAILABLE = True
except ImportError:
    PSYCOPG2_AVAILABLE = False

class DBLogger:
    def __init__(self, config):
        self.config = config
        self._warned = False
        self.conn = None

    def is_available(self):
        if not self.config.enabled:
            return False
        if not PSYCOPG2_AVAILABLE and not self._warned:
            print("WARNING: psycopg2 not found. Database logging disabled.")
            self._warned = True
        return PSYCOPG2_AVAILABLE

    def connect(self):
        """Establish database connection."""
        if not self.is_available() or self.conn:
            return
        
        try:
            self.conn = psycopg2.connect(self.config.dsn, connect_timeout=5)
            # Ensure table exists
            with self.conn.cursor() as cur:
                cur.execute(f"""
                    CREATE TABLE IF NOT EXISTS {self.config.table_name} (
                        id SERIAL PRIMARY KEY,
                        timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                        step INTEGER,
                        metrics JSONB
                    );
                """)
            self.conn.commit()
        except Exception as e:
            print(f"Error connecting to DB: {e}")
            self.conn = None

    def log_step(self, step, metrics):
        """Insert metrics into PostgreSQL."""
        if not self.is_available():
            return
            
        if not self.conn:
            self.connect()
            
        if not self.conn:
            return

        try:
            with self.conn.cursor() as cur:
                cur.execute(
                    f"INSERT INTO {self.config.table_name} (step, metrics) VALUES (%s, %s)",
                    (step, json.dumps(metrics))
                )
            self.conn.commit()
        except Exception as e:
            print(f"Error logging to DB: {e}")
            self.conn = None # Reset for retry next time