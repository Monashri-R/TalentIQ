
import sqlite3
import os
from flask import current_app


def get_db_connection():
    db_path = os.path.join(
        current_app.root_path,
        "talentiq.db"
    )

    connection = sqlite3.connect(db_path)
    connection.row_factory = sqlite3.Row

    return connection


def init_db():
    connection = get_db_connection()

    connection.execute("""
        CREATE TABLE IF NOT EXISTS screenings (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            resume_filename TEXT NOT NULL,
            resume_path TEXT NOT NULL,
            job_description TEXT NOT NULL,
            resume_text TEXT NOT NULL,
            match_score INTEGER NOT NULL,
            matching_skills TEXT,
            missing_skills TEXT,
            resume_skills TEXT,
            required_skills TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    connection.commit()
    connection.close()


def save_screening(
    resume_filename,
    resume_path,
    job_description,
    resume_text,
    result
):
    connection = get_db_connection()

    connection.execute("""
        INSERT INTO screenings (
            resume_filename,
            resume_path,
            job_description,
            resume_text,
            match_score,
            matching_skills,
            missing_skills,
            resume_skills,
            required_skills
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        resume_filename,
        resume_path,
        job_description,
        resume_text,
        result["score"],
        ", ".join(result["matching_skills"]),
        ", ".join(result["missing_skills"]),
        ", ".join(result["resume_skills"]),
        ", ".join(result["required_skills"])
    ))

    connection.commit()
    connection.close()


def get_all_screenings():
    connection = get_db_connection()

    screenings = connection.execute("""
        SELECT * FROM screenings
        ORDER BY id DESC
    """).fetchall()

    connection.close()

    return screenings


def get_screening_by_id(screening_id):
    connection = get_db_connection()

    screening = connection.execute("""
        SELECT * FROM screenings
        WHERE id = ?
    """, (screening_id,)).fetchone()

    connection.close()

    return screening
