import mysql.connector
from mysql.connector import errorcode
from flask_bcrypt import generate_password_hash


print("Conectando...")
try:
      conn = mysql.connector.connect(
            host='127.0.0.1',
            user='root',
            password='root'
      )
except mysql.connector.Error as err:
      if err.errno == errorcode.ER_ACCESS_DENIED_ERROR:
            print('Existe algo errado no nome de usuário ou senha')
      else:
            print(err)

cursor = conn.cursor()

cursor.execute("DROP DATABASE IF EXISTS `pokedex`;")

cursor.execute("CREATE DATABASE `pokedex`;")

cursor.execute("USE `pokedex`;")

# criando tabelas
TABLES = {}
TABLES['Pokemon'] = ('''
      CREATE TABLE `pokemon` (
      `id` int(11) NOT NULL AUTO_INCREMENT,
      `nome` varchar(50) NOT NULL,
      `tipo1` varchar(40) NOT NULL,
      `tipo2` varchar(20) NOT NULL,
      PRIMARY KEY (`id`)
      ) ENGINE=InnoDB DEFAULT CHARSET=utf8 COLLATE=utf8_bin;''')

TABLES['Usuarios'] = ('''
      CREATE TABLE `usuarios` (
      `nome` varchar(20) NOT NULL,
      `nick` varchar(8) NOT NULL,
      `senha` varchar(100) NOT NULL,
      PRIMARY KEY (`nick`)
      ) ENGINE=InnoDB DEFAULT CHARSET=utf8 COLLATE=utf8_bin;''')

for tabela_nome in TABLES:
      tabela_sql = TABLES[tabela_nome]
      try:
            print('Criando tabela {}:'.format(tabela_nome), end=' ')
            cursor.execute(tabela_sql)
      except mysql.connector.Error as err:
            if err.errno == errorcode.ER_TABLE_EXISTS_ERROR:
                  print('Já existe')
            else:
                  print(err.msg)
      else:
            print('OK')


# inserindo usuarios
usuario_sql = 'INSERT INTO usuarios (nome, nick, senha) VALUES (%s, %s, %s)'
usuarios = [
      ("Gabriel", "Galavas", generate_password_hash("12345").decode('utf-8')),
      ("Eu", "Eumesmo", generate_password_hash("eudenovo").decode('utf-8')),
]
cursor.executemany(usuario_sql, usuarios)

cursor.execute('select * from pokedex.usuarios')
print(' -------------  Usuários:  -------------')
for user in cursor.fetchall():
    print(user[1])

# inserindo jogos
pokenon_sql = 'INSERT INTO pokemon (nome, tipo1, tipo2) VALUES (%s, %s, %s)'
pokemon = [
      ('Jigglypuff', 'Normal', 'Fairy'),
      ('Rayquaza', 'Dragon', 'Flying'),
      ('Delfox', 'Fire', 'Pyschic'),
]
cursor.executemany(pokenon_sql, pokemon)

cursor.execute('select * from pokedex.pokemon')
print(' -------------  Pokemon:  -------------')
for pokemon in cursor.fetchall():
    print(pokemon[1])

# commitando se não nada tem efeito
conn.commit()

cursor.close()
conn.close()
