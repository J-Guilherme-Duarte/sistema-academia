CREATE TABLE IF NOT EXISTS alunos (
    id SERIAL PRIMARY KEY,
    nome VARCHAR(100) NOT NULL,
    plano VARCHAR(50) NOT NULL,
    vencimento DATE NOT NULL
);

CREATE TABLE IF NOT EXISTS treinos (
    id SERIAL PRIMARY KEY,
    aluno_id INTEGER NOT NULL,
    exercicio VARCHAR(100) NOT NULL,
    series INTEGER NOT NULL,
    repeticoes INTEGER NOT NULL,
    CONSTRAINT fk_treinos_aluno
        FOREIGN KEY (aluno_id)
        REFERENCES alunos(id)
        ON DELETE CASCADE
);
