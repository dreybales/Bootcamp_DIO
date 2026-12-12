import sqlite3

con = sqlite3.connect(":memory:")
cur = con.cursor()
cur.execute("PRAGMA foreign_keys = ON;")

cur.executescript("""
CREATE TABLE usuarios (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL
);

CREATE TABLE destinos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL
);

CREATE TABLE reservas (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    id_usuario INTEGER NOT NULL,
    id_destino INTEGER NOT NULL,
    FOREIGN KEY (id_usuario) REFERENCES usuarios(id),
    FOREIGN KEY (id_destino) REFERENCES destinos(id)
);

INSERT INTO usuarios (nome) VALUES ('Joao Silva');
INSERT INTO destinos (nome) VALUES ('Praia das Tartarugas');
""")

# 1. Reserva valida (usuario 1 + destino 1 existem)
cur.execute("INSERT INTO reservas (id_usuario, id_destino) VALUES (1, 1)")
print("Reserva valida gravada.")

# 2. Reserva orfa (usuario 999 nao existe)
try:
    cur.execute("INSERT INTO reservas (id_usuario, id_destino) VALUES (999, 1)")
except sqlite3.IntegrityError as erro:
    print(f"Bloqueado pelo banco: {erro}")

con.close()
