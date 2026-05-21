import sqlite3

conexao = sqlite3.connect("Registros.db") # link com banco
cursor = conexao.cursor() #obj que serve como mensageiro para o banco de dados
cursor.execute("PRAGMA foreign_keys = ON")

cursor.execute("""CREATE TABLE IF NOT EXISTS telefones(
               id_telefones INTEGER PRIMARY KEY AUTOINCREMENT ,
               code_contry TEXT NOT NULL,
               ddd_area TEXT NOT NULL , 
               numero_telefone TEXT NOT NULL 
               )""")
# Vai criar a tabela para a entrada de dados , se ela já existir so vai add direto nela
cursor.execute("""CREATE TABLE IF NOT EXISTS perguntas_de_seg(
               id_perguntas_seguranca INTEGER PRIMARY KEY AUTOINCREMENT ,
               pergunta_seguranca TEXT NOT NULL
               ) """)



cursor.execute("""CREATE TABLE IF NOT EXISTS usuarios(
               id_usuario INTEGER PRIMARY KEY AUTOINCREMENT,
               nome TEXT NOT NULL ,
               senha TEXT NOT NULL , 
               email TEXT UNIQUE NOT NULL,
               cpf TEXT UNIQUE NOT NULL,
               id_telefone INTEGER,
               nome_mae TEXT NOT NULL,
               id_pergunta_seguranca INTEGER ,
               resposta_pergunta_seguranca TEXT NOT NULL,
               backup_code TEXT NOT NULL ,
               created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP, 
               FOREIGN KEY(id_telefone)
                REFERENCES telefones(id_telefones),
               FOREIGN KEY(id_pergunta_seguranca)
                REFERENCES perguntas_de_seg(id_perguntas_seguranca)
               )""")

cursor.execute("""CREATE TABLE IF NOT EXISTS grupos(
               id_grupo INTEGER PRIMARY KEY AUTOINCREMENT,
               ref_grupo INTEGER UNIQUE ,
               id_user INTEGER,
               nome_grupo TEXT NOT NULL ,
               ativo BOOLEAN NOT NULL ,
               FOREIGN KEY(id_user)
               REFERENCES usuarios(id_usuario)
               )""")

cursor.execute("""CREATE  TABLE IF NOT EXISTS  active_generated_otp_user(
               id_otps_user  INTEGER PRIMARY KEY AUTOINCREMENT,
               id_user INTEGER,
               otp_code TEXT NOT NULL,
               usado BOOLEAN NOT NULL,
               created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
               valid_until TIMESTAMP DEFAULT CURRENT_TIMESTAMP ,
               FOREIGN KEY(id_user)
                REFERENCES usuarios(id_usuario)
               )""")

cursor.execute("""CREATE TABLE IF NOT EXISTS active_generated_otp_grups(
               id_otp_grups INTEGER PRIMARY KEY AUTOINCREMENT,
               id_group INTEGER,
               otp_code TEXT NOT NULL,
               used BOOLEAN NOT NULL,
               created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
               valid_until TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
               FOREIGN KEY (id_group)
                REFERENCES grupos(ref_grupo)
               )""")

cursor.execute("""CREATE TABLE IF NOT EXISTS convites(
               id_convite INTEGER PRIMARY KEY AUTOINCREMENT,
               from_usuario INTEGER,
               to_user INTEGER,
               referencia_grupo INTEGER,
                status TEXT CHECK(
        status IN ('pending', 'declined', 'accepted')) DEFAULT 'pending',
               created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
               FOREIGN KEY(referencia_grupo)
                REFERENCES grupos(ref_grupos),
               FOREIGN KEY(to_user)
                REFERENCES usuarios(id_usuario) ,
               FOREIGN KEY(from_usuario)
                REFERENCES usuarios(id_usuario)
               

               )""")