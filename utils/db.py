"""
Database utility module for the AI Fire Detection System.

Handles:
  - SQLite connection management
  - Auto-creation of required tables (detections, admins)
  - CRUD helpers for fire detection history
  - Admin credential storage & verification (hashed passwords)
"""

import sqlite3
import datetime
import os
from werkzeug.security import generate_password_hash, check_password_hash

# Database file lives alongside the app, persists across restarts/reboots
DB_PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "fire_detection.db")

# Default admin account credentials (used only on first run)
DEFAULT_ADMIN_USERNAME = "admin"
DEFAULT_ADMIN_PASSWORD = "admin123"


def get_connection():
    """Return a new SQLite connection (each call opens its own connection,
    which keeps things thread-safe for Flask's threaded dev server)."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    """Create the database file and required tables if they do not exist,
    and seed the default admin account."""
    conn = get_connection()
    cursor = conn.cursor()

    # Table for permanent fire/smoke detection history
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS detections (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT NOT NULL,
            time TEXT NOT NULL,
            detected_at TEXT NOT NULL,
            intensity TEXT NOT NULL,
            status TEXT NOT NULL
        )
    """)

    # Table for admin accounts (supports adding more admins later)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS admins (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL
        )
    """)

    conn.commit()

    # Seed the default admin account if no admins exist yet
    cursor.execute("SELECT COUNT(*) FROM admins")
    if cursor.fetchone()[0] == 0:
        cursor.execute(
            "INSERT INTO admins (username, password_hash) VALUES (?, ?)",
            (DEFAULT_ADMIN_USERNAME, generate_password_hash(DEFAULT_ADMIN_PASSWORD))
        )
        conn.commit()

    conn.close()


def add_detection(intensity, status="Fire Detected"):
    """Insert a new fire detection record into the database."""
    now = datetime.datetime.now()
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        """INSERT INTO detections (date, time, detected_at, intensity, status)
           VALUES (?, ?, ?, ?, ?)""",
        (
            now.strftime("%Y-%m-%d"),
            now.strftime("%H:%M:%S"),
            now.strftime("%Y-%m-%d %H:%M:%S"),
            intensity,
            status,
        )
    )
    conn.commit()
    conn.close()


def get_all_detections():
    """Return all detection records, newest first."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM detections ORDER BY id DESC")
    rows = cursor.fetchall()
    conn.close()
    return rows


def verify_admin(username, password):
    """Check the supplied username/password against stored (hashed) credentials.
    Returns True if valid, False otherwise."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT password_hash FROM admins WHERE username = ?", (username,))
    row = cursor.fetchone()
    conn.close()

    if row is None:
        return False

    return check_password_hash(row["password_hash"], password)


def add_admin(username, password):
    """Helper for adding additional admin accounts in the future."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT OR IGNORE INTO admins (username, password_hash) VALUES (?, ?)",
        (username, generate_password_hash(password))
    )
    conn.commit()
    conn.close()
