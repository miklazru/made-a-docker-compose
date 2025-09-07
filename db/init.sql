CREATE TABLE IF NOT EXISTS users (
    id SERIAL PRIMARY KEY,
    login VARCHAR(100),
    email VARCHAR(100),
    hashed_password VARCHAR(255)
);

INSERT INTO users (login, email, hashed_password) VALUES
('pavel', 'a@gmail.com', 'password1hash'),
('yura', 'b@gmail.com', 'password2hash');

