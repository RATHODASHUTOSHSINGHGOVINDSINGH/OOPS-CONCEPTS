from abc import ABC, abstractmethod

class Database(ABC):

    @classmethod
    @abstractmethod
    # cls refers to the class calling the method
    def connect(cls):
        pass

class MySQL(Database):
    @classmethod
    def connect(cls):
        print("Connecting to MySQL database")

class PostgreSQL(Database):
    @classmethod
    def connect(cls):
        print("Connecting to PostgreSQL")

MySQL.connect()
PostgreSQL.connect()
