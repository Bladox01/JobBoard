from config.config import Config

class Database:
    _connection = None
    
    @staticmethod
    def get_connection():
        if Database._connection is None:
            Database._connection = Config.get_db_connection()
        return Database._connection
    
    @staticmethod
    def close_connection():
        if Database._connection:
            Database._connection.close()
            Database._connection = None