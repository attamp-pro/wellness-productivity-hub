CREATE TABLE Users (
user_id INTEGER PRIMARY KEY AUTOINCREMENT,
name TEXT NOT NULL,
email TEXT UNIQUE NOT NULL,
password TEXT NOT NULL
);


CREATE TABLE Tasks (
task_id INTEGER PRIMARY KEY AUTOINCREMENT,
user_id INTEGER,
title TEXT,
description TEXT,
due_date TEXT,
status TEXT,
FOREIGN KEY (user_id) REFERENCES Users(user_id)
);


CREATE TABLE Mood (
mood_id INTEGER PRIMARY KEY AUTOINCREMENT,
user_id INTEGER,
date TEXT,
mood_level INTEGER,
notes TEXT,
FOREIGN KEY (user_id) REFERENCES Users(user_id)
);


CREATE TABLE Learning (
learning_id INTEGER PRIMARY KEY AUTOINCREMENT,
user_id INTEGER,
topic TEXT,
progress INTEGER,
date TEXT,
FOREIGN KEY (user_id) REFERENCES Users(user_id)
);