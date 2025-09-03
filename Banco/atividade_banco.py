import sqlite3

# Exercício 1 Poggers:

banco = sqlite3.connect("empresa.db")


cursor = banco.cursor()

cursor.execute("SELECT nome, salario FROM funcionario") 
cursor.execute("SELECT * FROM funcionarios WHERE nome = 'Carla'")
cursor.execute("SELECT nome, cargo FROM funcionarios WHERE departamento = 'TI'")

print(cursor.fetchall())


#-------------------------------------------------------------------------

# Exercício 2:

banco = sqlite3.connect("escola.db")


cursor = banco.cursor()

cursor.execute("SELECT nome, nota FROM alunos") 
cursor.execute("SELECT * FROM alunos WHERE id = '3'")
cursor.execute("SELECT * FROM alunos WHERE nota >= '7'")

print(cursor.fetchall())



#-------------------------------------------------------------------------

# Exercício 3:

banco = sqlite3.connect("loja.db")


cursor = banco.cursor()

cursor.execute("SELECT produto, cliente FROM vendas") 
cursor.execute("SELECT * FROM vendas WHERE Cliente = 'João'")
cursor.execute("SELECT * FROM vendas WHERE Preco_unitario > '50'")

print(cursor.fetchall())



#-------------------------------------------------------------------------

# Exercício 4:

banco = sqlite3.connect("cinema.db")


cursor = banco.cursor()

cursor.execute("SELECT titulo, genero FROM filmes") 
cursor.execute("SELECT * FROM filmes WHERE titulo = 'Matrix'")
cursor.execute("SELECT titulo, avaliacao FROM filmes WHERE ano > '2010'")

print(cursor.fetchall())
