CREATE TABLE IF NOT EXISTS alunos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    nota REAL NOT NULL
);

INSERT INTO alunos (nome, nota) VALUES ('Ana', 9.5);
INSERT INTO alunos (nome, nota) VALUES ('Bruno', 8.0);

SELECT id, nome, nota FROM alunos ORDER BY nota DESC;
