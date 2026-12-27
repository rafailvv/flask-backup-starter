CREATE TABLE notes (
    id integer GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    body varchar(160) NOT NULL
);
INSERT INTO notes (body) VALUES ('Проверить подключение к PostgreSQL');
