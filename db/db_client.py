from sqlalchemy import create_engine, text
from utils.config import Config

class DBClient:
    def __init__(self):
        self.engine = create_engine(Config.DB_URL)

    def execute_query(self, query, params=None):
        with self.engine.connect() as conn:
            result = conn.execute(text(query), params or {})
            return [dict(row._mapping) for row in result]
