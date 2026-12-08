import sqlite3
import hashlib
from datetime import datetime, timedelta

DB_NAME = "helpdesk.db"


def get_connection():
    conn = sqlite3.connect(DB_NAME, check_same_thread=False)
    conn.execute("PRAGMA foreign_keys = ON")
    conn.row_factory = sqlite3.Row
    return conn


def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()


def init_db():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            full_name TEXT NOT NULL,
            department TEXT NOT NULL DEFAULT 'Operations',
            password_hash TEXT NOT NULL,
            role TEXT NOT NULL CHECK(role IN ('User', 'Engineer', 'Admin')),
            created_at TEXT NOT NULL
        )
        """
    )

    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS tickets (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            ticket_code TEXT UNIQUE NOT NULL,
            title TEXT NOT NULL,
            description TEXT NOT NULL,
            category TEXT NOT NULL,
            priority TEXT NOT NULL,
            status TEXT NOT NULL DEFAULT 'Open',
            ai_suggestion TEXT,
            resolution_notes TEXT DEFAULT '',
            created_by INTEGER NOT NULL,
            assigned_to INTEGER,
            created_at TEXT NOT NULL,
            updated_at TEXT NOT NULL,
            FOREIGN KEY (created_by) REFERENCES users(id),
            FOREIGN KEY (assigned_to) REFERENCES users(id)
        )
        """
    )

    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS ticket_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            ticket_id INTEGER NOT NULL,
            action_by TEXT NOT NULL,
            action_detail TEXT NOT NULL,
            timestamp TEXT NOT NULL,
            FOREIGN KEY (ticket_id) REFERENCES tickets(id) ON DELETE CASCADE
        )
        """
    )

    cursor.execute("SELECT COUNT(*) as cnt FROM users")
    if cursor.fetchone()["cnt"] == 0:
        base_time = datetime.now() - timedelta(days=2)
        t0 = base_time.strftime("%Y-%m-%d %H:%M:%S")
        t1 = (base_time + timedelta(hours=4)).strftime("%Y-%m-%d %H:%M:%S")
        t2 = (base_time + timedelta(hours=18)).strftime("%Y-%m-%d %H:%M:%S")
        t3 = (base_time + timedelta(hours=30)).strftime("%Y-%m-%d %H:%M:%S")

        default_users = [
            ("admin", "Vikram Deshmukh", "IT Governance", hash_password("admin123"), "Admin", t0),
            ("engineer", "Alex Rivera", "Infrastructure & Support", hash_password("eng123"), "Engineer", t0),
            ("engineer2", "Priya Nair", "Network & Security", hash_password("eng123"), "Engineer", t0),
            ("user", "Samira Patel", "Finance & Analytics", hash_password("user123"), "User", t0),
        ]
        cursor.executemany(
            "INSERT INTO users (username, full_name, department, password_hash, role, created_at) VALUES (?, ?, ?, ?, ?, ?)",
            default_users,
        )

        sample_tickets = [
            (
                "INC-1001",
                "Corporate VPN fails with authentication timeout",
                "Unable to connect to corporate VPN from remote network. Client hangs at 80% and throws timeout error.",
                "Network & Connectivity",
                "High",
                "In Progress",
                "1. Toggle Wi-Fi off and on, or verify Ethernet cable connection.\n2. Restart the corporate VPN client and test external internet reachability.\n3. Flush local DNS resolver cache (ipconfig /flushdns) if internal hosts fail.",
                "Verified RADIUS gateway logs; resetting user VPN profile token.",
                4,
                2,
                t1,
                t2,
            ),
            (
                "INC-1002",
                "Suspicious phishing invoice email received in Finance",
                "Received an external email claiming overdue wire transfer with an executable attachment.",
                "Security & Compliance",
                "Critical",
                "Resolved",
                "1. Isolate the workstation from Wi-Fi and wired networks immediately.\n2. Do not interact with suspicious attachments, links, or prompts.\n3. Escalated automatically to Security Operations for incident containment.",
                "Quarantined message across Exchange tenant and blocked sender domain at perimeter gateway.",
                4,
                3,
                t2,
                t3,
            ),
            (
                "INC-1003",
                "Request software license for Power BI Pro",
                "Need Power BI Pro workspace publishing license assigned to my corporate account for Q4 reporting.",
                "Software & Applications",
                "Low",
                "Open",
                "1. Terminate hung processes via Task Manager and relaunch the application.\n2. Check Software Center / OS Settings for pending security or app patches.\n3. Confirm active seat license assignment under your directory profile.",
                "",
                4,
                None,
                t3,
                t3,
            ),
        ]
        cursor.executemany(
            """
            INSERT INTO tickets (
                ticket_code, title, description, category, priority, status,
                ai_suggestion, resolution_notes, created_by, assigned_to, created_at, updated_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            sample_tickets,
        )

        sample_logs = [
            (1, "Samira Patel", "Ticket raised under Network & Connectivity (Priority: High)", t1),
            (1, "Alex Rivera", "Assigned to Alex Rivera and status changed to In Progress", t2),
            (2, "Samira Patel", "Ticket raised under Security & Compliance (Priority: Critical)", t2),
            (2, "Priya Nair", "Status updated to Resolved with containment notes", t3),
            (3, "Samira Patel", "Ticket raised under Software & Applications (Priority: Low)", t3),
        ]
        cursor.executemany(
            "INSERT INTO ticket_logs (ticket_id, action_by, action_detail, timestamp) VALUES (?, ?, ?, ?)",
            sample_logs,
        )

    conn.commit()
    conn.close()


def create_user(username, full_name, password, department="General", role="User"):
    conn = get_connection()
    cursor = conn.cursor()
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    try:
        cursor.execute(
            "INSERT INTO users (username, full_name, department, password_hash, role, created_at) VALUES (?, ?, ?, ?, ?, ?)",
            (username.strip().lower(), full_name.strip(), department.strip(), hash_password(password), role, now),
        )
        conn.commit()
        return True, "Account created successfully."
    except sqlite3.IntegrityError:
        return False, "Username already exists."
    finally:
        conn.close()


def authenticate_user(username, password):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "SELECT * FROM users WHERE username = ? AND password_hash = ?",
        (username.strip().lower(), hash_password(password)),
    )
    user = cursor.fetchone()
    conn.close()
    return dict(user) if user else None


def get_all_users():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, username, full_name, department, role, created_at FROM users ORDER BY id ASC")
    rows = [dict(r) for r in cursor.fetchall()]
    conn.close()
    return rows


def get_engineers():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, full_name, username, department FROM users WHERE role = 'Engineer'")
    rows = [dict(r) for r in cursor.fetchall()]
    conn.close()
    return rows


def update_user_role(user_id, new_role):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("UPDATE users SET role = ? WHERE id = ?", (new_role, user_id))
    conn.commit()
    conn.close()


def create_ticket(title, description, category, priority, ai_suggestion, created_by, creator_name):
    conn = get_connection()
    cursor = conn.cursor()
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    cursor.execute("SELECT COALESCE(MAX(id), 0) + 1 as next_id FROM tickets")
    next_id = cursor.fetchone()["next_id"]
    ticket_code = f"INC-{1000 + next_id}"

    cursor.execute(
        """
        INSERT INTO tickets (
            ticket_code, title, description, category, priority, status,
            ai_suggestion, created_by, created_at, updated_at
        )
        VALUES (?, ?, ?, ?, ?, 'Open', ?, ?, ?, ?)
        """,
        (ticket_code, title.strip(), description.strip(), category, priority, ai_suggestion, created_by, now, now),
    )
    ticket_id = cursor.lastrowid

    cursor.execute(
        "INSERT INTO ticket_logs (ticket_id, action_by, action_detail, timestamp) VALUES (?, ?, ?, ?)",
        (ticket_id, creator_name, f"Ticket created | Category: {category} | Priority: {priority}", now),
    )

    conn.commit()
    conn.close()
    return ticket_code


def get_tickets_by_user(user_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        """
        SELECT t.*, u.full_name as engineer_name
        FROM tickets t
        LEFT JOIN users u ON t.assigned_to = u.id
        WHERE t.created_by = ?
        ORDER BY t.created_at DESC
        """,
        (user_id,),
    )
    rows = [dict(r) for r in cursor.fetchall()]
    conn.close()
    return rows


def get_all_tickets():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        """
        SELECT t.*, c.full_name as creator_name, c.department as creator_dept, e.full_name as engineer_name
        FROM tickets t
        JOIN users c ON t.created_by = c.id
        LEFT JOIN users e ON t.assigned_to = e.id
        ORDER BY 
            CASE t.priority
                WHEN 'Critical' THEN 1
                WHEN 'High' THEN 2
                WHEN 'Medium' THEN 3
                WHEN 'Low' THEN 4
            END,
            t.created_at DESC
        """
    )
    rows = [dict(r) for r in cursor.fetchall()]
    conn.close()
    return rows


def get_ticket_logs(ticket_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "SELECT action_by, action_detail, timestamp FROM ticket_logs WHERE ticket_id = ? ORDER BY id ASC",
        (ticket_id,),
    )
    rows = [dict(r) for r in cursor.fetchall()]
    conn.close()
    return rows


def update_ticket(ticket_id, status, assigned_to, resolution_notes, actor_name, priority=None, category=None):
    conn = get_connection()
    cursor = conn.cursor()
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    cursor.execute("SELECT status, priority, category, assigned_to FROM tickets WHERE id = ?", (ticket_id,))
    current = cursor.fetchone()

    new_priority = priority if priority else current["priority"]
    new_category = category if category else current["category"]

    cursor.execute(
        """
        UPDATE tickets
        SET status = ?, assigned_to = ?, resolution_notes = ?, priority = ?, category = ?, updated_at = ?
        WHERE id = ?
        """,
        (status, assigned_to, resolution_notes.strip(), new_priority, new_category, now, ticket_id),
    )

    changes = [f"Status: {status}", f"Priority: {new_priority}"]
    if category:
        changes.append(f"Category: {new_category}")
    if resolution_notes.strip():
        changes.append("Resolution notes updated")

    cursor.execute(
        "INSERT INTO ticket_logs (ticket_id, action_by, action_detail, timestamp) VALUES (?, ?, ?, ?)",
        (ticket_id, actor_name, "Updated ticket (" + ", ".join(changes) + ")", now),
    )

    conn.commit()
    conn.close()
