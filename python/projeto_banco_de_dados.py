import sqlite3

conexao = sqlite3.connect("banco_de_dados.db")
cursor = conexao.cursor()


cursor.execute("CREATE TABLE  IF NOT EXISTS usuarios (id INTEGER key, nome TEXT)")
cursor.execute("INSERT INTO usuarios Values (1, 'Enrico')")




conexao.commit()

cursor.execute("SELECT * FROM usuarios")
print(cursor.fetchall())