CREATE DATABASE IF NOT EXISTS prepare_lessons;
USE prepare_lessons;

CREATE TABLE lessons (
    id INT AUTO_INCREMENT PRIMARY KEY,
    prompt TEXT NOT NULL,
    outline TEXT,
    courseware TEXT,
    teaching_guide TEXT,
    handout TEXT,
    homework TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE files (
    id INT AUTO_INCREMENT PRIMARY KEY,
    lesson_id INT,
    file_name VARCHAR(255),
    file_type VARCHAR(50),
    file_path VARCHAR(500),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (lesson_id) REFERENCES lessons(id)
);
