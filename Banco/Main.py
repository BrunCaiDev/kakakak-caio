import sqlite3

# Criamento do banco pae firmeza na roça

banco = sqlite3.connect("banco.db")


cursor = banco.cursor()


cursor.execute("CREATE TABLE Informações (Cliente text, Produto text, Preço REAL, Validade DATE, Categoria text )")

cursor.execute("INSERT INTO Informações VALUES('Caiox', 'Dipirona', '10' , '18/12/2029', 'anti-inflamatório' )")


banco.commit()


cursor.execute("SELECT * FROM Informações")
print(cursor.fetchall())