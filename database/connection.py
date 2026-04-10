import sqlite3
def create_connection():
    return sqlite3.Connection('storage.db')
if __name__=='__main__':
    create_connection()
    print('database connected succesfully')
