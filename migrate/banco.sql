CREATE DATABASE IF NOT EXISTS freelancer_db;
USE freelancer_db;

CREATE TABLE IF NOT EXISTS usuarios (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(100) NOT NULL,
    email VARCHAR(100) NOT NULL UNIQUE,
    senha VARCHAR(255) NOT NULL
);

CREATE TABLE IF NOT EXISTS projetos (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nome_projeto VARCHAR(150) NOT NULL,
    cliente VARCHAR(100) NOT NULL,
    prazo_entrega DATE NOT NULL,
    valor DECIMAL(10, 2) NOT NULL,
    status ENUM('Proposta', 'Em Andamento', 'Concluído') NOT NULL DEFAULT 'Proposta'
);
