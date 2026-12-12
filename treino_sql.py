import sqlite3
from tkinter import INSERT

con = sqlite3.connect("viagens.db")
cur = con.cursor()

cur.executescript("""
CREATE TABLE IF NOT EXISTS usuarios (
    id INTEGER,
    nome TEXT NOT NULL,
    email TEXT NOT NULL UNIQUE,
    endereco TEXT NOT NULL,
    data_nascimento TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS destinos (
    id INTEGER,
    nome TEXT NOT NULL UNIQUE,
    descricao TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS reservas (
    id INTEGER,
    id_usuario INTEGER,
    id_destino INTEGER,
    data TEXT,
    status TEXT DEFAULT 'pendente'
);
""")

# Troque ou acrescente os comandos da aula aqui:
# cur.execute(""" 
# INSERT INTO usuarios (id, nome, email, data_nascimento, endereco)
# VALUES (1, 'André Machado', 'test@test.com', '1990-10-05', 'Av das Rosas, 100 - Bairro Alto Araraquara/SP')
# """)
#cur.execute("""
#INSERT INTO destinos (id, nome, descricao)
#VALUES (1, 'Praia do Rosa', 'Linda Praia')
#""")
#cur.execute("""
#INSERT INTO reservas (id, id_usuario, id_destino, data, status)
#VALUES (1, 1, 1, '2026-12-20', 'pendente')
# """)

#cur.executescript("""
#INSERT INTO usuarios (id, nome, email, data_nascimento, endereco) VALUES
#(1, 'João Silva', 'joao@example.com', '1990-05-15', 'Rua A, 123, Cidade X, Estado Y'),
#(2, 'Maria Santos', 'maria@example.com', '1985-08-22', 'Rua B, 456, Cidade Y, Estado Z'),
#(3, 'Pedro Souza', 'pedro@example.com', '1998-02-10', 'Avenida C, 789, Cidade X, Estado Y');

#INSERT INTO destinos (id, nome, descricao) VALUES
#(1, 'Praia das Tartarugas', 'Uma bela praia com areias brancas e mar cristalino'),
#(2, 'Cachoeira do Vale Verde', 'Uma cachoeira exuberante cercada por natureza'),
#(3, 'Cidade Histórica de Pedra Alta', 'Uma cidade rica em história e arquitetura');

#INSERT INTO reservas (id, id_usuario, id_destino, data, status) VALUES
#(1, 1, 2, '2023-07-10', 'confirmada'),
#(2, 2, 1, '2023-08-05', 'pendente'),
#(3, 3, 3, '2023-09-20', 'cancelada');
#""")

# UPDATE usuarios SET id = 4 WHERE email = 'joao@example.com';

#cur.executescript(""" DELETE FROM destinos WHERE nome = 'Cidade Histórica de Pedra Alta'; """)

##cur.executescript("""
#CREATE TABLE usuarios_nova (
#id INTEGER,
#nome TEXT NOT NULL,
#email TEXT NOT NULL UNIQUE,
#data_nascimento TEXT NOT NULL,
#endereco TEXT NOT NULL
#);

#INSERT INTO usuarios_nova (id, nome, email, data_nascimento, endereco)
#SELECT id, nome, email, data_nascimento, endereco FROM usuarios;

#DROP TABLE usuarios;

#ALTER TABLE usuarios_nova RENAME TO usuarios;
#""")
con.commit()


for tabela in ("usuarios",):
    print(f"--- {tabela} ---")

    for linha in cur.execute("SELECT * FROM usuarios"):
        print(linha)

con.close()
