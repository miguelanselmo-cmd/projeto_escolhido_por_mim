CREATE DATABASE IF NOT EXISTS freelancer_db;
USE freelancer_db;

CREATE TABLE IF NOT EXISTS tb_usuarios (
    login VARCHAR(50) PRIMARY KEY,
    nome VARCHAR(100) NOT NULL,
    senha VARCHAR(255) NOT NULL
);

CREATE TABLE IF NOT EXISTS tb_projetos (
    id_projeto INT AUTO_INCREMENT PRIMARY KEY,
    nome_projeto VARCHAR(150) NOT NULL,
    cliente VARCHAR(100) NOT NULL,
    prazo_entrega VARCHAR(20) NOT NULL,
    valor DECIMAL(10, 2) NOT NULL,
    status ENUM('Proposta', 'Em Andamento', 'Concluído') NOT NULL DEFAULT 'Proposta',
    login VARCHAR(50) NOT NULL,
    FOREIGN KEY (login) REFERENCES tb_usuarios(login) ON DELETE CASCADE
);
