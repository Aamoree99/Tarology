-- init.sql
-- Создаём пользователя и базу (если ещё не созданы)
-- Заменяй пароли и имена по необходимости
CREATE USER tarology_user WITH PASSWORD 'secretpass';
CREATE DATABASE tarology OWNER tarology_user;

\c tarology

-- Таблица пользователей
CREATE TABLE users_user (
    id SERIAL PRIMARY KEY,
    username VARCHAR(150) NOT NULL UNIQUE,
    password VARCHAR(128) NOT NULL,
    email VARCHAR(254) NOT NULL,
    first_name VARCHAR(150),
    last_name VARCHAR(150),
    is_active BOOLEAN NOT NULL DEFAULT TRUE,
    is_staff BOOLEAN NOT NULL DEFAULT FALSE,
    is_superuser BOOLEAN NOT NULL DEFAULT FALSE,
    date_joined TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT now(),
    balance INTEGER NOT NULL DEFAULT 0,
    free_questions INTEGER NOT NULL DEFAULT 0
);

-- Таблица тарологов
CREATE TABLE tarot_tarologist (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    description TEXT,
    avg_response_minutes INTEGER NOT NULL DEFAULT 10
);

-- Таблица тем
CREATE TABLE tarot_topic (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL
);

-- Таблица вопросов
CREATE TABLE tarot_question (
    id SERIAL PRIMARY KEY,
    user_id INTEGER REFERENCES users_user(id) ON DELETE CASCADE,
    tarologist_id INTEGER REFERENCES tarot_tarologist(id) ON DELETE CASCADE,
    topic_id INTEGER REFERENCES tarot_topic(id) ON DELETE SET NULL,
    question_text TEXT NOT NULL,
    answer_text TEXT,
    status VARCHAR(10) NOT NULL DEFAULT 'pending',
    created_at TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT now(),
    ready_at TIMESTAMP WITH TIME ZONE
);

-- Таблица заказов / оплат
CREATE TABLE tarot_order (
    id SERIAL PRIMARY KEY,
    user_id INTEGER REFERENCES users_user(id) ON DELETE CASCADE,
    created_at TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT now(),
    updated_at TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT now(),
    amount NUMERIC(10,2) NOT NULL,
    questions_count INTEGER NOT NULL DEFAULT 0,
    status VARCHAR(10) NOT NULL DEFAULT 'pending',
    payment_id VARCHAR(255)
);

-- Индексы для быстрого поиска
CREATE INDEX idx_question_status ON tarot_question(status);
CREATE INDEX idx_order_status ON tarot_order(status);
CREATE INDEX idx_order_user ON tarot_order(user_id);
