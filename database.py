
import sqlite3
import os
import hashlib
import secrets

DB = os.path.join(os.path.dirname(os.path.abspath(__file__)), "smart_campus.db")


def load_private_config():
    """Load admin credentials from Streamlit Cloud Secrets or local .env."""
    config = {}

    # 1. Streamlit Cloud Secrets
    try:
        import streamlit as st

        for key in ["ADMIN_NAME", "ADMIN_EMAIL", "ADMIN_PASSWORD"]:
            if key in st.secrets:
                config[key] = str(st.secrets[key])

    except Exception:
        pass

    # 2. Local .env fallback
    env_path = os.path.join(
        os.path.dirname(os.path.abspath(__file__)), ".env"
    )

    if os.path.exists(env_path):
        with open(env_path, "r", encoding="utf-8") as file:
            for line in file:
                line = line.strip()

                if not line or line.startswith("#") or "=" not in line:
                    continue

                key, value = line.split("=", 1)
                key = key.strip()
                value = value.strip().strip('"').strip("'")

                config.setdefault(key, value)

    return config


def connect():
    con = sqlite3.connect(DB)
    con.row_factory = sqlite3.Row
    return con


def pw_hash(password, salt=None):
    salt = salt or secrets.token_hex(16)

    hashed = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode(),
        salt.encode(),
        180000
    ).hex()

    return salt + "$" + hashed


def verify(password, stored):
    try:
        salt, _ = stored.split("$", 1)

        return secrets.compare_digest(
            pw_hash(password, salt),
            stored
        )

    except (ValueError, AttributeError):
        return False


def init_db():

    config = load_private_config()

    admin_name = config.get(
        "ADMIN_NAME", "Campus Administrator"
    ).strip()

    admin_email = config.get(
        "ADMIN_EMAIL", ""
    ).strip().lower()

    admin_password = config.get(
        "ADMIN_PASSWORD", ""
    )

    with connect() as c:

        c.execute("""
            CREATE TABLE IF NOT EXISTS users(
                id INTEGER PRIMARY KEY,
                name TEXT NOT NULL,
                email TEXT UNIQUE NOT NULL,
                password TEXT NOT NULL,
                role TEXT DEFAULT 'student'
            )
        """)

        c.execute("""
            CREATE TABLE IF NOT EXISTS complaints(
                id INTEGER PRIMARY KEY,
                user_id INTEGER,
                title TEXT,
                category TEXT,
                building TEXT,
                floor TEXT,
                room TEXT,
                description TEXT,
                image_path TEXT,
                priority TEXT,
                ai_summary TEXT,
                status TEXT DEFAULT 'Pending',
                rating INTEGER,
                feedback TEXT,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY(user_id) REFERENCES users(id)
            )
        """)

        # Remove the old demo admin account.
        c.execute(
            "DELETE FROM users WHERE email = ?",
            ("admin@smartcampus.com",)
        )

        # Create or update the configured admin account.
        if admin_email and admin_password:

            if len(admin_password) < 10:
                raise ValueError(
                    "Admin password must contain at least 10 characters."
                )

            existing = c.execute(
                "SELECT id FROM users WHERE email = ?",
                (admin_email,)
            ).fetchone()

            if existing:

                c.execute("""
                    UPDATE users
                    SET name = ?,
                        password = ?,
                        role = 'admin'
                    WHERE email = ?
                """, (
                    admin_name,
                    pw_hash(admin_password),
                    admin_email
                ))

            else:

                c.execute("""
                    INSERT INTO users(name, email, password, role)
                    VALUES (?, ?, ?, 'admin')
                """, (
                    admin_name,
                    admin_email,
                    pw_hash(admin_password)
                ))


def create_user(name, email, password):

    try:
        with connect() as c:

            c.execute("""
                INSERT INTO users(name, email, password, role)
                VALUES (?, ?, ?, 'student')
            """, (
                name.strip(),
                email.strip().lower(),
                pw_hash(password)
            ))

        return True

    except sqlite3.IntegrityError:
        return False


def authenticate(email, password):

    with connect() as c:

        r = c.execute(
            "SELECT * FROM users WHERE email = ?",
            (email.strip().lower(),)
        ).fetchone()

    if r and verify(password, r["password"]):

        return {
            "id": r["id"],
            "name": r["name"],
            "email": r["email"],
            "role": r["role"]
        }

    return None


def add_complaint(
    uid, title, category, building,
    floor, room, desc, image, priority, summary
):

    with connect() as c:

        cur = c.execute("""
            INSERT INTO complaints(
                user_id, title, category, building,
                floor, room, description, image_path,
                priority, ai_summary
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            uid, title, category, building,
            floor, room, desc, image, priority, summary
        ))

        return cur.lastrowid


def get_user_complaints(uid):

    with connect() as c:

        return c.execute("""
            SELECT * FROM complaints
            WHERE user_id = ?
            ORDER BY id DESC
        """, (uid,)).fetchall()


def get_all_complaints():

    with connect() as c:

        return c.execute("""
            SELECT complaints.*,
                   users.name AS student_name,
                   users.email
            FROM complaints
            JOIN users ON users.id = complaints.user_id
            ORDER BY complaints.id DESC
        """).fetchall()


def update_status(cid, status):

    with connect() as c:

        c.execute(
            "UPDATE complaints SET status = ? WHERE id = ?",
            (status, cid)
        )


def save_feedback(cid, rating, feedback):

    with connect() as c:

        c.execute("""
            UPDATE complaints
            SET rating = ?, feedback = ?
            WHERE id = ?
        """, (rating, feedback, cid))


def stats():

    with connect() as c:

        total = c.execute(
            "SELECT COUNT(*) n FROM complaints"
        ).fetchone()["n"]

        pending = c.execute(
            "SELECT COUNT(*) n FROM complaints WHERE status='Pending'"
        ).fetchone()["n"]

        progress = c.execute(
            "SELECT COUNT(*) n FROM complaints WHERE status='In Progress'"
        ).fetchone()["n"]

        resolved = c.execute(
            "SELECT COUNT(*) n FROM complaints WHERE status='Resolved'"
        ).fetchone()["n"]

    return {
        "total": total,
        "pending": pending,
        "progress": progress,
        "resolved": resolved
    }
