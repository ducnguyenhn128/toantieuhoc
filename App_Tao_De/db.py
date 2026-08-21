# -*- coding: utf-8 -*-
"""SQLite database module for Talent Math app."""
import sqlite3
import os
from datetime import datetime
from werkzeug.security import generate_password_hash, check_password_hash

HERE = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(HERE, "data.db")


def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_db()
    cur = conn.cursor()
    cur.executescript("""
        CREATE TABLE IF NOT EXISTS teachers (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            full_name TEXT NOT NULL,
            role TEXT DEFAULT 'teacher',
            created_at TEXT DEFAULT (datetime('now','localtime'))
        );
        CREATE TABLE IF NOT EXISTS worksheets (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            teacher_id INTEGER NOT NULL,
            title TEXT NOT NULL,
            grade INTEGER,
            period TEXT,
            export_date TEXT,
            file_path TEXT,
            created_at TEXT DEFAULT (datetime('now','localtime')),
            FOREIGN KEY (teacher_id) REFERENCES teachers(id)
        );
        CREATE TABLE IF NOT EXISTS logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            teacher_id INTEGER,
            action TEXT NOT NULL,
            details TEXT,
            ip_address TEXT,
            created_at TEXT DEFAULT (datetime('now','localtime')),
            FOREIGN KEY (teacher_id) REFERENCES teachers(id)
        );
        CREATE INDEX IF NOT EXISTS idx_worksheets_teacher ON worksheets(teacher_id);
        CREATE INDEX IF NOT EXISTS idx_logs_teacher ON logs(teacher_id);
    """)
    # Migration: add export_date if missing
    cols = [r[1] for r in cur.execute("PRAGMA table_info(worksheets)").fetchall()]
    if "export_date" not in cols:
        cur.execute("ALTER TABLE worksheets ADD COLUMN export_date TEXT")
    conn.commit()
    conn.close()


def create_teacher(username, password, full_name, role="teacher"):
    pw_hash = generate_password_hash(password)
    conn = get_db()
    try:
        cur = conn.cursor()
        cur.execute("INSERT INTO teachers (username, password_hash, full_name, role) VALUES (?,?,?,?)",
                    (username, pw_hash, full_name, role))
        conn.commit()
        return cur.lastrowid
    except sqlite3.IntegrityError:
        return None
    finally:
        conn.close()


def get_teacher_by_username(username):
    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT * FROM teachers WHERE username = ?", (username,))
    row = cur.fetchone()
    conn.close()
    return dict(row) if row else None


def get_teacher_by_id(tid):
    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT * FROM teachers WHERE id = ?", (tid,))
    row = cur.fetchone()
    conn.close()
    return dict(row) if row else None


def list_teachers():
    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT id, username, full_name, role, created_at FROM teachers ORDER BY id")
    rows = [dict(r) for r in cur.fetchall()]
    conn.close()
    return rows


def verify_password(teacher, password):
    return check_password_hash(teacher["password_hash"], password)


def log_action(teacher_id, action, details=None, ip_address=None):
    conn = get_db()
    cur = conn.cursor()
    cur.execute("INSERT INTO logs (teacher_id, action, details, ip_address) VALUES (?,?,?,?)",
                (teacher_id, action, details, ip_address))
    conn.commit()
    conn.close()


def create_worksheet(teacher_id, title, grade, period, file_path, export_date=None):
    conn = get_db()
    cur = conn.cursor()
    cur.execute("INSERT INTO worksheets (teacher_id, title, grade, period, export_date, file_path) VALUES (?,?,?,?,?,?)",
                (teacher_id, title, grade, period, export_date, file_path))
    conn.commit()
    wid = cur.lastrowid
    conn.close()
    return wid


def get_worksheets(teacher_id=None, limit=50):
    conn = get_db()
    cur = conn.cursor()
    if teacher_id:
        cur.execute("SELECT w.*, t.full_name FROM worksheets w JOIN teachers t ON w.teacher_id=t.id WHERE w.teacher_id=? ORDER BY w.created_at DESC LIMIT ?",
                    (teacher_id, limit))
    else:
        cur.execute("SELECT w.*, t.full_name FROM worksheets w JOIN teachers t ON w.teacher_id=t.id ORDER BY w.created_at DESC LIMIT ?",
                    (limit,))
    rows = [dict(r) for r in cur.fetchall()]
    conn.close()
    return rows


def get_logs(teacher_id=None, limit=100):
    conn = get_db()
    cur = conn.cursor()
    if teacher_id:
        cur.execute("SELECT l.*, t.full_name FROM logs l JOIN teachers t ON l.teacher_id=t.id WHERE l.teacher_id=? ORDER BY l.created_at DESC LIMIT ?",
                    (teacher_id, limit))
    else:
        cur.execute("SELECT l.*, t.full_name FROM logs l JOIN teachers t ON l.teacher_id=t.id ORDER BY l.created_at DESC LIMIT ?",
                    (limit,))
    rows = [dict(r) for r in cur.fetchall()]
    conn.close()
    return rows


def delete_teacher(tid):
    conn = get_db()
    cur = conn.cursor()
    cur.execute("DELETE FROM teachers WHERE id=?", (tid,))
    conn.commit()
    conn.close()
