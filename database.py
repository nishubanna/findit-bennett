"""
Database module for FindIt@Bennett - Smart Campus Lost & Found System.
Handles SQLite connection, schema definition, seeding, and data operations.
"""

import sqlite3
import os
import json
from datetime import datetime, timedelta
from werkzeug.security import generate_password_hash, check_password_hash

DB_PATH = os.path.join(os.path.dirname(__file__), 'data', 'findit.db')


def get_db():
    """Get a database connection with dict-like row factory and concurrency support."""
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    conn = sqlite3.connect(DB_PATH, timeout=30.0)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    conn.execute("PRAGMA journal_mode = WAL")
    return conn


def init_db():
    """Initialize database tables and seed sample data if empty."""
    conn = get_db()
    cursor = conn.cursor()

    # Users Table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        email TEXT UNIQUE NOT NULL,
        password_hash TEXT NOT NULL,
        phone TEXT,
        roll_number TEXT,
        department TEXT,
        role TEXT DEFAULT 'student',
        is_verified INTEGER DEFAULT 1,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    # Items Table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS items (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT NOT NULL,
        type TEXT NOT NULL CHECK (type IN ('lost', 'found')),
        category TEXT NOT NULL,
        description TEXT NOT NULL,
        location TEXT NOT NULL,
        date_lost_found TEXT NOT NULL,
        time_lost_found TEXT,
        image_url TEXT,
        reporter_id INTEGER REFERENCES users(id) ON DELETE SET NULL,
        reporter_name TEXT NOT NULL,
        reporter_email TEXT NOT NULL,
        reporter_phone TEXT NOT NULL,
        identifying_info TEXT,
        current_holder_location TEXT,
        status TEXT DEFAULT 'active' CHECK (status IN ('active', 'claimed', 'returned', 'rejected')),
        is_approved INTEGER DEFAULT 1,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    # Claims Table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS claims (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        item_id INTEGER NOT NULL REFERENCES items(id) ON DELETE CASCADE,
        claimant_id INTEGER REFERENCES users(id) ON DELETE SET NULL,
        claimant_name TEXT NOT NULL,
        claimant_email TEXT NOT NULL,
        claimant_phone TEXT NOT NULL,
        proof_description TEXT NOT NULL,
        proof_image_url TEXT,
        status TEXT DEFAULT 'pending' CHECK (status IN ('pending', 'approved', 'rejected', 'completed')),
        admin_notes TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    # Contact Requests Table (for secure contact authorization)
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS contact_requests (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        item_id INTEGER NOT NULL REFERENCES items(id) ON DELETE CASCADE,
        requester_id INTEGER REFERENCES users(id) ON DELETE SET NULL,
        requester_name TEXT NOT NULL,
        requester_email TEXT NOT NULL,
        requester_phone TEXT NOT NULL,
        message TEXT NOT NULL,
        status TEXT DEFAULT 'pending' CHECK (status IN ('pending', 'approved', 'declined')),
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    # Activity/Audit Log Table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS activity_logs (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER REFERENCES users(id) ON DELETE SET NULL,
        action TEXT NOT NULL,
        details TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    conn.commit()

    # Check if admin user exists; if not, seed users and demo items
    cursor.execute("SELECT COUNT(*) as count FROM users")
    user_count = cursor.fetchone()['count']

    if user_count == 0:
        seed_sample_data(conn)

    conn.close()


def seed_sample_data(conn):
    """Seed Bennett University realistic demo items, admin, and student accounts."""
    cursor = conn.cursor()

    # 1. Seed Admin & Student Users
    admin_pw = generate_password_hash("admin123")
    student_pw = generate_password_hash("student123")

    users_data = [
        ("Campus Security Admin", "admin@bennett.edu.in", admin_pw, "0120-7199300", "BU-ADMIN-01", "Campus Safety & Proctor Office", "admin", 1),
        ("Aarav Mehta", "aarav.mehta@bennett.edu.in", student_pw, "9876543210", "E22CSEU0412", "School of Computer Science & Engineering (SCSET)", "student", 1),
        ("Sneha Iyer", "sneha.iyer@bennett.edu.in", student_pw, "9811223344", "E23MEDU0105", "School of Media & Liberal Arts", "student", 1),
        ("Rohan Gupta", "rohan.gupta@bennett.edu.in", student_pw, "9922334455", "E21MBAU0089", "School of Management (SOM)", "student", 1),
        ("Dr. Priya Sharma", "priya.sharma@bennett.edu.in", student_pw, "9712345678", "FAC-CSE-42", "Department of Computer Science (Faculty)", "faculty", 1),
    ]

    cursor.executemany("""
    INSERT INTO users (name, email, password_hash, phone, roll_number, department, role, is_verified)
    VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """, users_data)

    admin_id = 1
    aarav_id = 2
    sneha_id = 3
    rohan_id = 4
    priya_id = 5

    # 2. Seed Realistic Demo Items for Bennett University Campus
    today = datetime.now()
    yesterday = today - timedelta(days=1)
    two_days_ago = today - timedelta(days=2)
    three_days_ago = today - timedelta(days=3)
    five_days_ago = today - timedelta(days=5)

    items_data = [
        (
            "Dell 65W USB-C Laptop Charger",
            "lost",
            "Electronics",
            "Original black Dell 65W oval-shaped USB-C charger. Forgot it connected to the power strip on table 4 during CSE Lab Session. Has a small yellow smiley sticker near the wall plug.",
            "Academic Block B - Computing Lab 102",
            yesterday.strftime("%Y-%m-%d"),
            "16:30",
            "/static/images/sample-charger.svg",
            aarav_id,
            "Aarav Mehta",
            "aarav.mehta@bennett.edu.in",
            "9876543210",
            "Yellow smiley sticker on the adapter body and slight wear on the cable neck.",
            "Lost on Table 4 near front projector",
            "active",
            1
        ),
        (
            "Tupperware Aquasafe Blue Water Bottle",
            "found",
            "Others",
            "Dark blue 1-litre Tupperware flip-top water bottle found on the study desk. In clean condition with some cold water inside.",
            "Central Library - 2nd Floor Silent Reading Area",
            today.strftime("%Y-%m-%d"),
            "11:15",
            "/static/images/sample-bottle.svg",
            sneha_id,
            "Sneha Iyer",
            "sneha.iyer@bennett.edu.in",
            "9811223344",
            "A white 'BU Marathon 2024' sticker pasted on the side.",
            "Deposited at Central Library Circulation Desk with Mr. Rakesh",
            "active",
            1
        ),
        (
            "Black Wildcraft Laptop Backpack",
            "lost",
            "Bags",
            "Wildcraft 30L black backpack with neon orange zippers. Contains 2 notebooks, an umbrella, and a blue pencil pouch. Lost while having lunch at the cafeteria.",
            "Cafeteria / Food Court - Ground Floor",
            yesterday.strftime("%Y-%m-%d"),
            "14:00",
            "/static/images/sample-backpack.svg",
            rohan_id,
            "Rohan Gupta",
            "rohan.gupta@bennett.edu.in",
            "9922334455",
            "Small silver carabiner clipped to the right shoulder strap.",
            "Left under table #18 near Subway counter",
            "active",
            1
        ),
        (
            "boAt Airdopes 141 Wireless Earbuds (Active Black)",
            "found",
            "Electronics",
            "Found a matte black boAt Airdopes 141 charging case with both earbuds inside. Found resting on the bench near court 2.",
            "Bennett Sports Complex - Indoor Badminton Court",
            two_days_ago.strftime("%Y-%m-%d"),
            "18:45",
            "/static/images/sample-earbuds.svg",
            priya_id,
            "Dr. Priya Sharma",
            "priya.sharma@bennett.edu.in",
            "9712345678",
            "Case has a tiny scratch on the boAt logo. Bluetooth device name shows initials 'AK'.",
            "Handed to Sports Complex In-charge desk (Coach Vikram)",
            "active",
            1
        ),
        (
            "Bennett University Student ID Card",
            "found",
            "ID Cards",
            "Official RFID Bennett University ID Card with blue BU lanyard. Card belongs to: 'Rahul Sharma', Enrolment: E23CSEU0123. Found dropped near the security scanner.",
            "Main Security Gate 1 - Turnstiles",
            today.strftime("%Y-%m-%d"),
            "09:10",
            "/static/images/sample-idcard.svg",
            admin_id,
            "Campus Security Admin",
            "admin@bennett.edu.in",
            "0120-7199300",
            "Photo ID matches 2nd year B.Tech student with blue RFID chip holder.",
            "Available for collection at Security Gate 1 Control Room with verification",
            "active",
            1
        ),
        (
            "Casio fx-991EX ClassWiz Scientific Calculator",
            "lost",
            "Stationery",
            "Black Casio fx-991EX ClassWiz high-resolution scientific calculator with sliding cover. Crucial for upcoming mid-term exams.",
            "Academic Block C - Room 302 (Auditorium)",
            three_days_ago.strftime("%Y-%m-%d"),
            "12:20",
            "/static/images/sample-calculator.svg",
            aarav_id,
            "Aarav Mehta",
            "aarav.mehta@bennett.edu.in",
            "9876543210",
            "Name initials 'A.M.' engraved on the inside of the sliding protective cover.",
            "Believed left on seat row D, chair 8",
            "active",
            1
        ),
        (
            "Apple iPhone 13 (Starlight White, 128GB)",
            "found",
            "Electronics",
            "Apple iPhone 13 in Starlight White color with a clear MagSafe case. Phone is locked with a PIN. Lock screen displays a sunset photograph.",
            "Academic Block A - Ground Floor Atrium",
            two_days_ago.strftime("%Y-%m-%d"),
            "17:30",
            "/static/images/sample-phone.svg",
            sneha_id,
            "Sneha Iyer",
            "sneha.iyer@bennett.edu.in",
            "9811223344",
            "Clear transparent silicone cover with an Airtel 5G SIM card inside.",
            "Deposited safely with Academic Block A Reception Officer",
            "claimed",
            1
        ),
        (
            "Navy Blue Bennett University Varsity Hoodie",
            "lost",
            "Clothing",
            "Official Bennett University blue hoodie, size L, with white BU crest on the chest and 'Times Group' printed on the cuff. Warm fleece material.",
            "Bennett Sports Complex - Football Field Bleachers",
            five_days_ago.strftime("%Y-%m-%d"),
            "19:00",
            "/static/images/sample-hoodie.svg",
            rohan_id,
            "Rohan Gupta",
            "rohan.gupta@bennett.edu.in",
            "9922334455",
            "Small tear repaired with blue thread near the left pocket.",
            "Left on the third row of concrete stands",
            "returned",
            1
        ),
        (
            "Engineering Mathematics Volume 1 - Spiral Notebook",
            "found",
            "Books",
            "Thick spiral-bound 300 pages Classmate notebook filled with calculus and differential equations lecture notes from Prof. Mukherjee's class.",
            "Academic Block A - Room 204",
            two_days_ago.strftime("%Y-%m-%d"),
            "13:45",
            "/static/images/sample-notebook.svg",
            priya_id,
            "Dr. Priya Sharma",
            "priya.sharma@bennett.edu.in",
            "9712345678",
            "Green cover with 'CSE Batch 2024 Math-I' written in black marker on page 1.",
            "Kept in Room 204 teacher's podium drawer",
            "active",
            1
        )
    ]

    cursor.executemany("""
    INSERT INTO items (
        title, type, category, description, location, date_lost_found, time_lost_found,
        image_url, reporter_id, reporter_name, reporter_email, reporter_phone,
        identifying_info, current_holder_location, status, is_approved
    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, items_data)

    # 3. Seed a Demo Claim Request
    # Phone (item id 7) has a pending claim from Aarav
    cursor.execute("""
    INSERT INTO claims (
        item_id, claimant_id, claimant_name, claimant_email, claimant_phone,
        proof_description, status, admin_notes
    ) VALUES (
        7, ?, 'Kabir Verma', 'kabir.verma@bennett.edu.in', '9899001122',
        'The iPhone has my family photo at Marine Drive Mumbai on lock screen. The passcode starts with 2 and IMEI ends with 8812. Invoice from Apple Store Saket is available on request.',
        'pending', 'Owner has contacted security; verification scheduled for 3 PM.'
    )
    """, (aarav_id,))

    # 4. Seed Activity Logs
    cursor.execute("""
    INSERT INTO activity_logs (user_id, action, details)
    VALUES
    (1, 'SYSTEM_INIT', 'FindIt@Bennett database initialized with campus zones and security verification.'),
    (2, 'REPORT_LOST', 'Reported lost Dell 65W Charger in Academic Block B.'),
    (3, 'REPORT_FOUND', 'Reported found Tupperware Water Bottle in Central Library.')
    """)

    conn.commit()


# ==========================================
# Helper Database Query Functions
# ==========================================

def get_stats():
    """Calculate real-time statistics for homepage and admin dashboards."""
    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) as total FROM items WHERE is_approved = 1")
    total_listings = cursor.fetchone()['total']

    cursor.execute("SELECT COUNT(*) as lost FROM items WHERE type = 'lost' AND is_approved = 1")
    total_lost = cursor.fetchone()['lost']

    cursor.execute("SELECT COUNT(*) as found FROM items WHERE type = 'found' AND is_approved = 1")
    total_found = cursor.fetchone()['found']

    cursor.execute("SELECT COUNT(*) as returned FROM items WHERE status = 'returned'")
    total_returned = cursor.fetchone()['returned']

    cursor.execute("SELECT COUNT(*) as active FROM items WHERE status = 'active' AND is_approved = 1")
    total_active = cursor.fetchone()['active']

    cursor.execute("SELECT COUNT(*) as pending_claims FROM claims WHERE status = 'pending'")
    pending_claims = cursor.fetchone()['pending_claims']

    cursor.execute("SELECT COUNT(*) as users_count FROM users")
    total_users = cursor.fetchone()['users_count']

    # Recovery rate percentage
    recovery_rate = 0
    if total_listings > 0:
        recovery_rate = round((total_returned / total_listings) * 100, 1)

    conn.close()
    return {
        "total_listings": total_listings,
        "total_lost": total_lost,
        "total_found": total_found,
        "total_returned": total_returned,
        "total_active": total_active,
        "pending_claims": pending_claims,
        "total_users": total_users,
        "recovery_rate": recovery_rate
    }


def search_items(query=None, item_type=None, category=None, location=None, status=None, date_filter=None, sort_by='newest'):
    """Search and filter items with flexible criteria."""
    conn = get_db()
    cursor = conn.cursor()

    sql = "SELECT * FROM items WHERE is_approved = 1"
    params = []

    if query and query.strip():
        sql += " AND (title LIKE ? OR description LIKE ? OR location LIKE ? OR category LIKE ?)"
        q = f"%{query.strip()}%"
        params.extend([q, q, q, q])

    if item_type and item_type.lower() in ('lost', 'found'):
        sql += " AND type = ?"
        params.append(item_type.lower())

    if category and category.strip() and category != 'All':
        sql += " AND category = ?"
        params.append(category.strip())

    if location and location.strip() and location != 'All':
        sql += " AND location LIKE ?"
        params.append(f"%{location.strip()}%")

    if status and status.strip() and status != 'All':
        sql += " AND status = ?"
        params.append(status.strip().lower())

    if date_filter:
        today = datetime.now()
        if date_filter == 'today':
            sql += " AND date_lost_found = ?"
            params.append(today.strftime("%Y-%m-%d"))
        elif date_filter == 'week':
            week_ago = (today - timedelta(days=7)).strftime("%Y-%m-%d")
            sql += " AND date_lost_found >= ?"
            params.append(week_ago)
        elif date_filter == 'month':
            month_ago = (today - timedelta(days=30)).strftime("%Y-%m-%d")
            sql += " AND date_lost_found >= ?"
            params.append(month_ago)

    if sort_by == 'oldest':
        sql += " ORDER BY date_lost_found ASC, id ASC"
    else:  # newest default
        sql += " ORDER BY date_lost_found DESC, id DESC"

    cursor.execute(sql, params)
    items = [dict(row) for row in cursor.fetchall()]
    conn.close()
    return items


def get_item_by_id(item_id):
    """Retrieve an item by primary key."""
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM items WHERE id = ?", (item_id,))
    row = cursor.fetchone()
    conn.close()
    return dict(row) if row else None


def find_similar_items(item_id, limit=3):
    """Smart matching: finds opposite-type items with matching category or keywords."""
    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM items WHERE id = ?", (item_id,))
    target = cursor.fetchone()
    if not target:
        conn.close()
        return []

    target_type = target['type']
    opposite_type = 'found' if target_type == 'lost' else 'lost'
    target_category = target['category']
    target_title_words = [w.lower() for w in target['title'].split() if len(w) > 3]

    # Query items of opposite type with same category or active status
    cursor.execute("""
    SELECT * FROM items
    WHERE id != ? AND type = ? AND is_approved = 1 AND status = 'active'
    ORDER BY date_lost_found DESC
    """, (item_id, opposite_type))

    candidates = [dict(row) for row in cursor.fetchall()]
    conn.close()

    # Score candidates
    scored = []
    for cand in candidates:
        score = 0
        if cand['category'] == target_category:
            score += 4
        # check title keywords
        cand_words = [w.lower() for w in cand['title'].split()]
        matches = set(target_title_words).intersection(cand_words)
        score += len(matches) * 3
        # check location overlap
        if any(loc_part in cand['location'].lower() for loc_part in ['library', 'block a', 'block b', 'block c', 'cafeteria', 'sports', 'hostel']):
            for key in ['library', 'block a', 'block b', 'block c', 'cafeteria', 'sports', 'hostel']:
                if key in target['location'].lower() and key in cand['location'].lower():
                    score += 2

        if score > 0:
            scored.append((score, cand))

    scored.sort(key=lambda x: x[0], reverse=True)
    return [cand for _, cand in scored[:limit]]
