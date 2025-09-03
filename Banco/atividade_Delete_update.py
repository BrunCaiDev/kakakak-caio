import sqlite3


banco = sqlite3.connect("ricardaofather.db")


cursor = banco.cursor()

print(cursor.fetchall())





#----------------------------------------------------

# UPDATE

cursor.execute(" UPDATE funcionarios SET salario = salario * 1.10 WHERE departamento = 'TI' ")

cursor.execute(" UPDATE funcionarios SET telefone = '(11) 98888-7777' WHERE pnome = 'Raiane' ")

cursor.execute(" UPDATE funcionarios SET departamento = 'TI' WHERE cpf = '55167030104' ")

cursor.execute(" UPDATE funcionarios SET cargo = 'Analista' WHERE snome = 'Pereira' ")



#----------------------------------------------------

# DELETE

cursor.execute("DELETE  FROM  funcionarios WHERE idade <20 ")

cursor.execute("DELETE  FROM  funcionarios WHERE pnome = 'Victor' ")

cursor.execute("DELETE  FROM  funcionarios WHERE departamento = 'Marketing' ")


banco.commit()

