from abc import ABC, abstractmethod


class Database(ABC):
    @abstractmethod
    def query(self, sql):
        pass


class RealDatabase(Database):
    def query(self, sql):
        print("Executing query: " + sql)


class DatabaseProxy(Database):
    def __init__(self, hasAccess):
        self.realDatabase = RealDatabase()
        self.hasAccess = hasAccess

    def query(self, sql):
        if self.hasAccess:
            self.realDatabase.query(sql)
        else:
            print("Access denied. Query cannot be executed.")


userDb = DatabaseProxy(False)
adminDb = DatabaseProxy(True)

userDb.query("SELECT * FROM users")
adminDb.query("SELECT * FROM users")