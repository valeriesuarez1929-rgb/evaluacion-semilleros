import pymysql

def conectar():
    return pymysql.connect(
        host="localhost",
        user="root",
        password="danna21",
        database="semilleros",
        cursorclass=pymysql.cursors.DictCursor
    )