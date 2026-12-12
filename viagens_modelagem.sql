-- Modelagem relacional (Bloco 2) - referencia SQL (MariaDB)
-- Marca: dreybales

CREATE TABLE usuarios (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(255) NOT NULL,
    email VARCHAR(255) NOT NULL UNIQUE,
    data_nascimento DATE NOT NULL,
    endereco VARCHAR(100) NOT NULL
);

CREATE TABLE destinos (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(255) NOT NULL UNIQUE,
    descricao VARCHAR(255) NOT NULL
);

CREATE TABLE reservas (
    id INT AUTO_INCREMENT PRIMARY KEY,
    id_usuario INT NOT NULL,
    id_destino INT NOT NULL,
    data DATE NOT NULL,
    status VARCHAR(50) DEFAULT 'pendente',
    FOREIGN KEY (id_usuario) REFERENCES usuarios(id),
    FOREIGN KEY (id_destino) REFERENCES destinos(id)
);

INSERT INTO usuarios (nome, email, data_nascimento, endereco) VALUES
('Joao Silva', 'joao@example.com', '1990-05-15', 'Rua A, 123, Cidade X, Estado Y'),
('Maria Santos', 'maria@example.com', '1985-08-22', 'Rua B, 456, Cidade Y, Estado Z');

INSERT INTO destinos (nome, descricao) VALUES
('Praia das Tartarugas', 'Praia de areias brancas'),
('Cachoeira do Vale Verde', 'Cachoeira cercada por natureza');

INSERT INTO reservas (id_usuario, id_destino, data, status) VALUES
(1, 2, '2023-07-10', 'confirmada');

SELECT * FROM reservas WHERE status = 'confirmada';
UPDATE reservas SET status = 'confirmada' WHERE id = 1;
DELETE FROM reservas WHERE id = 999;
