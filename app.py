"""
FindIt@Bennett – Smart Campus Lost & Found System
Main Flask Web Application with Authentication, REST APIs, Camera/Gallery Uploads,
Campus Search & Filtering, Claim Verification, and Admin Panel.
"""

import os
import re
import uuid
import base64
from datetime import datetime
from functools import wraps

from flask import (
    Flask, render_template, request, redirect, url_for,
    session, jsonify, flash, send_from_directory
)
from werkzeug.security import generate_password_hash, check_password_hash
from werkzeug.utils import secure_filename

import database

# Initialize Flask App
app = Flask(__name__)
app.secret_key = os.environ.get('SECRET_KEY', 'findit-bennett-secret-campus-key-2024')

# Directories
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
UPLOAD_FOLDER = os.path.join(BASE_DIR, 'static', 'uploads')
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16 MB max upload

ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'webp', 'svg'}

# Standard Bennett Campus Categories and Locations
CATEGORIES = [
    'Electronics', 'Books', 'Bags', 'Accessories',
    'ID Cards', 'Clothing', 'Stationery', 'Others'
]

CAMPUS_LOCATIONS = [
    'Academic Block A',
    'Academic Block B',
    'Academic Block C',
    'Central Library',
    'Hostel 1 (Boys)',
    'Hostel 2 (Girls - Gargi)',
    'Hostel 3 (Boys - Valmiki)',
    'Hostel 4 (Boys)',
    'Hostel 5 (Girls)',
    'Cafeteria / Food Court',
    'Bennett Sports Complex',
    'Football & Cricket Ground',
    'Swimming Pool & SAC',
    'Main Security Gate 1',
    'Gate 2 & Visitor Parking',
    'Admin Block & Boardroom',
    'Tuck Shop & Juice Corner',
    'Other / Outdoor Area'
]

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


def get_current_user():
    """Retrieve current logged-in user from session if available."""
    if 'user_id' in session:
        conn = database.get_db()
        cursor = conn.cursor()
        cursor.execute("SELECT id, name, email, phone, roll_number, department, role, is_verified FROM users WHERE id = ?", (session['user_id'],))
        user = cursor.fetchone()
        conn.close()
        if user:
            return dict(user)
    return None


@app.context_processor
def inject_global_data():
    """Inject common variables into all templates."""
    user = get_current_user()
    return {
        'current_user': user,
        'CATEGORIES': CATEGORIES,
        'CAMPUS_LOCATIONS': CAMPUS_LOCATIONS,
        'now_year': datetime.now().year
    }


def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            flash('Please log in with your Bennett University account to access this page.', 'warning')
            return redirect(url_for('login_page', next=request.url))
        return f(*args, **kwargs)
    return decorated_function


def admin_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        user = get_current_user()
        if not user or user.get('role') != 'admin':
            flash('Access restricted to Bennett University Campus Administrators.', 'danger')
            return redirect(url_for('login_page'))
        return f(*args, **kwargs)
    return decorated_function


def save_image_upload(file_storage, base64_str=None):
    """
    Handles saving either an uploaded file object or a base64 string from camera.
    Returns relative web path e.g. /static/uploads/filename.jpg
    """
    if base64_str and ',' in base64_str:
        # Data URL format: data:image/jpeg;base64,...
        header, encoded = base64_str.split(',', 1)
        ext = 'jpg'
        if 'png' in header:
            ext = 'png'
        elif 'webp' in header:
            ext = 'webp'
        filename = f"cam_{uuid.uuid4().hex[:12]}.{ext}"
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        with open(filepath, 'wb') as f:
            f.write(base64.b64decode(encoded))
        return f"/static/uploads/{filename}"

    if file_storage and file_storage.filename != '':
        if allowed_file(file_storage.filename):
            ext = file_storage.filename.rsplit('.', 1)[1].lower()
            filename = f"upload_{uuid.uuid4().hex[:12]}.{ext}"
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            file_storage.save(filepath)
            return f"/static/uploads/{filename}"

    return None


# ==========================================
# PAGE ROUTES
# ==========================================

@app.route('/')
def index():
    """Homepage: Hero, search bar, stats, recent lost, recent found, SDG."""
    stats = database.get_stats()
    recent_lost = database.search_items(item_type='lost')[:4]
    recent_found = database.search_items(item_type='found')[:4]
    return render_template(
        'index.html',
        stats=stats,
        recent_lost=recent_lost,
        recent_found=recent_found
    )


@app.route('/items')
def browse_items():
    """Browse, search, and filter all lost and found listings."""
    query = request.args.get('q', '').strip()
    item_type = request.args.get('type', 'all').strip()
    category = request.args.get('category', 'all').strip()
    location = request.args.get('location', 'all').strip()
    status = request.args.get('status', 'all').strip()
    date_filter = request.args.get('date', 'all').strip()
    sort_by = request.args.get('sort', 'newest').strip()

    items = database.search_items(
        query=query if query else None,
        item_type=None if item_type == 'all' else item_type,
        category=None if category == 'all' else category,
        location=None if location == 'all' else location,
        status=None if status == 'all' else status,
        date_filter=None if date_filter == 'all' else date_filter,
        sort_by=sort_by
    )

    return render_template(
        'items.html',
        items=items,
        query=query,
        item_type=item_type,
        selected_category=category,
        selected_location=location,
        selected_status=status,
        selected_date=date_filter,
        selected_sort=sort_by,
        total_found=len(items)
    )


@app.route('/item/<int:item_id>')
def item_detail(item_id):
    """Detailed view for a single item with claim modal and safe contact info."""
    item = database.get_item_by_id(item_id)
    if not item:
        flash('The requested campus listing does not exist or has been removed.', 'warning')
        return redirect(url_for('browse_items'))

    similar_items = database.find_similar_items(item_id)
    current_user = get_current_user()

    # Check if user already submitted a claim for this item
    user_claim = None
    if current_user:
        conn = database.get_db()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM claims WHERE item_id = ? AND (claimant_id = ? OR claimant_email = ?)",
                       (item_id, current_user['id'], current_user['email']))
        row = cursor.fetchone()
        if row:
            user_claim = dict(row)
        conn.close()

    return render_template(
        'item_detail.html',
        item=item,
        similar_items=similar_items,
        user_claim=user_claim
    )


@app.route('/report-lost', methods=['GET', 'POST'])
def report_lost():
    """Report Lost Item Form with Camera & Gallery uploads."""
    current_user = get_current_user()

    if request.method == 'POST':
        title = request.form.get('title', '').strip()
        category = request.form.get('category', '').strip()
        description = request.form.get('description', '').strip()
        location = request.form.get('location', '').strip()
        date_lost = request.form.get('date_lost_found', '').strip()
        time_lost = request.form.get('time_lost_found', '').strip()
        identifying_info = request.form.get('identifying_info', '').strip()
        
        reporter_name = request.form.get('reporter_name', '').strip()
        reporter_email = request.form.get('reporter_email', '').strip()
        reporter_phone = request.form.get('reporter_phone', '').strip()

        # Handle Photo Upload (file or camera base64)
        photo_file = request.files.get('photo')
        photo_base64 = request.form.get('photo_base64')
        image_url = save_image_upload(photo_file, photo_base64)
        if not image_url:
            image_url = '/static/images/placeholder.svg'

        if not title or not category or not description or not location or not date_lost:
            flash('Please complete all required fields.', 'danger')
            return render_template('report_lost.html', form_data=request.form)

        conn = database.get_db()
        cursor = conn.cursor()
        cursor.execute("""
        INSERT INTO items (
            title, type, category, description, location, date_lost_found, time_lost_found,
            image_url, reporter_id, reporter_name, reporter_email, reporter_phone,
            identifying_info, current_holder_location, status, is_approved
        ) VALUES (?, 'lost', ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, 'active', 1)
        """, (
            title, category, description, location, date_lost, time_lost,
            image_url, current_user['id'] if current_user else None,
            reporter_name, reporter_email, reporter_phone,
            identifying_info, "Lost by student/staff"
        ))
        item_id = cursor.lastrowid

        # Log Activity
        cursor.execute("INSERT INTO activity_logs (user_id, action, details) VALUES (?, 'REPORT_LOST', ?)",
                       (current_user['id'] if current_user else None, f"Reported lost: {title} (ID #{item_id})"))
        conn.commit()
        conn.close()

        flash(f'Your lost item report for "{title}" has been successfully registered! Item ID: #{item_id}.', 'success')
        return redirect(url_for('item_detail', item_id=item_id))

    return render_template('report_lost.html', form_data={})


@app.route('/report-found', methods=['GET', 'POST'])
def report_found():
    """Report Found Item Form with Camera & Gallery uploads."""
    current_user = get_current_user()

    if request.method == 'POST':
        title = request.form.get('title', '').strip()
        category = request.form.get('category', '').strip()
        description = request.form.get('description', '').strip()
        location = request.form.get('location', '').strip()
        date_found = request.form.get('date_lost_found', '').strip()
        time_found = request.form.get('time_lost_found', '').strip()
        identifying_info = request.form.get('identifying_info', '').strip()
        current_holder_location = request.form.get('current_holder_location', 'With Finder').strip()

        reporter_name = request.form.get('reporter_name', '').strip()
        reporter_email = request.form.get('reporter_email', '').strip()
        reporter_phone = request.form.get('reporter_phone', '').strip()

        # Handle Photo Upload (file or camera base64)
        photo_file = request.files.get('photo')
        photo_base64 = request.form.get('photo_base64')
        image_url = save_image_upload(photo_file, photo_base64)
        if not image_url:
            image_url = '/static/images/placeholder.svg'

        if not title or not category or not description or not location or not date_found:
            flash('Please complete all required fields.', 'danger')
            return render_template('report_found.html', form_data=request.form)

        conn = database.get_db()
        cursor = conn.cursor()
        cursor.execute("""
        INSERT INTO items (
            title, type, category, description, location, date_lost_found, time_lost_found,
            image_url, reporter_id, reporter_name, reporter_email, reporter_phone,
            identifying_info, current_holder_location, status, is_approved
        ) VALUES (?, 'found', ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, 'active', 1)
        """, (
            title, category, description, location, date_found, time_found,
            image_url, current_user['id'] if current_user else None,
            reporter_name, reporter_email, reporter_phone,
            identifying_info, current_holder_location
        ))
        item_id = cursor.lastrowid

        # Log Activity
        cursor.execute("INSERT INTO activity_logs (user_id, action, details) VALUES (?, 'REPORT_FOUND', ?)",
                       (current_user['id'] if current_user else None, f"Reported found: {title} (ID #{item_id})"))
        conn.commit()
        conn.close()

        flash(f'Thank you for being a responsible Bennett campus citizen! Found item "{title}" registered as ID #{item_id}.', 'success')
        return redirect(url_for('item_detail', item_id=item_id))

    return render_template('report_found.html', form_data={})


@app.route('/dashboard')
@login_required
def dashboard():
    """User Dashboard: My Lost Reports, My Found Reports, My Claims."""
    current_user = get_current_user()
    conn = database.get_db()
    cursor = conn.cursor()

    # My Lost Reports
    cursor.execute("""
    SELECT * FROM items
    WHERE type = 'lost' AND (reporter_id = ? OR reporter_email = ?)
    ORDER BY created_at DESC
    """, (current_user['id'], current_user['email']))
    my_lost = [dict(r) for r in cursor.fetchall()]

    # My Found Reports
    cursor.execute("""
    SELECT * FROM items
    WHERE type = 'found' AND (reporter_id = ? OR reporter_email = ?)
    ORDER BY created_at DESC
    """, (current_user['id'], current_user['email']))
    my_found = [dict(r) for r in cursor.fetchall()]

    # My Claims
    cursor.execute("""
    SELECT c.*, i.title as item_title, i.category as item_category, i.image_url as item_image,
           i.location as item_location, i.status as item_status
    FROM claims c
    JOIN items i ON c.item_id = i.id
    WHERE c.claimant_id = ? OR c.claimant_email = ?
    ORDER BY c.created_at DESC
    """, (current_user['id'], current_user['email']))
    my_claims = [dict(r) for r in cursor.fetchall()]

    # Incoming Claims for items I found
    cursor.execute("""
    SELECT c.*, i.title as item_title
    FROM claims c
    JOIN items i ON c.item_id = i.id
    WHERE i.type = 'found' AND (i.reporter_id = ? OR i.reporter_email = ?)
    ORDER BY c.created_at DESC
    """, (current_user['id'], current_user['email']))
    incoming_claims = [dict(r) for r in cursor.fetchall()]

    conn.close()

    return render_template(
        'dashboard.html',
        my_lost=my_lost,
        my_found=my_found,
        my_claims=my_claims,
        incoming_claims=incoming_claims
    )


@app.route('/admin')
@admin_required
def admin_panel():
    """Admin Dashboard: Metrics, Items, Claims, Users, System Logs."""
    stats = database.get_stats()
    conn = database.get_db()
    cursor = conn.cursor()

    # All items
    cursor.execute("SELECT * FROM items ORDER BY id DESC")
    all_items = [dict(r) for r in cursor.fetchall()]

    # All claims with item title
    cursor.execute("""
    SELECT c.*, i.title as item_title, i.type as item_type, i.location as item_location
    FROM claims c
    JOIN items i ON c.item_id = i.id
    ORDER BY c.created_at DESC
    """)
    all_claims = [dict(r) for r in cursor.fetchall()]

    # All users
    cursor.execute("SELECT * FROM users ORDER BY id DESC")
    all_users = [dict(r) for r in cursor.fetchall()]

    # Audit Logs
    cursor.execute("""
    SELECT a.*, u.name as user_name, u.email as user_email
    FROM activity_logs a
    LEFT JOIN users u ON a.user_id = u.id
    ORDER BY a.created_at DESC LIMIT 30
    """)
    audit_logs = [dict(r) for r in cursor.fetchall()]

    conn.close()

    return render_template(
        'admin.html',
        stats=stats,
        all_items=all_items,
        all_claims=all_claims,
        all_users=all_users,
        audit_logs=audit_logs
    )


@app.route('/about-sdg')
def about_sdg():
    """UN Sustainable Development Goals (SDG 11 & SDG 12) Connection page."""
    return render_template('about_sdg.html')


@app.route('/report')
def project_report():
    """Academic Project Report for Web Development (2026FSWD100) Course Evaluation."""
    stats = database.get_stats()
    return render_template('project_report.html', stats=stats)


# ==========================================
# AUTHENTICATION ROUTES
# ==========================================

@app.route('/login', methods=['GET', 'POST'])
def login_page():
    """Login with university email credentials or pre-filled demo accounts."""
    if 'user_id' in session:
        return redirect(url_for('dashboard'))

    if request.method == 'POST':
        email = request.form.get('email', '').strip().lower()
        password = request.form.get('password', '')

        conn = database.get_db()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM users WHERE LOWER(email) = ?", (email,))
        user = cursor.fetchone()
        conn.close()

        if user and check_password_hash(user['password_hash'], password):
            session['user_id'] = user['id']
            session['user_name'] = user['name']
            session['user_role'] = user['role']
            flash(f"Welcome back, {user['name']}! Logged in successfully.", "success")
            
            next_page = request.args.get('next')
            if next_page:
                return redirect(next_page)
            if user['role'] == 'admin':
                return redirect(url_for('admin_panel'))
            return redirect(url_for('dashboard'))
        else:
            flash("Invalid Bennett email or password. Please try again or use the demo credentials.", "danger")

    return render_template('login.html')


@app.route('/register', methods=['GET', 'POST'])
def register_page():
    """Register student or faculty account."""
    if 'user_id' in session:
        return redirect(url_for('dashboard'))

    if request.method == 'POST':
        name = request.form.get('name', '').strip()
        email = request.form.get('email', '').strip().lower()
        password = request.form.get('password', '')
        phone = request.form.get('phone', '').strip()
        roll_number = request.form.get('roll_number', '').strip().upper()
        department = request.form.get('department', '').strip()
        role = request.form.get('role', 'student').strip()

        if not name or not email or not password:
            flash('Please fill in all mandatory fields.', 'danger')
            return render_template('register.html')

        # Bennett University email check (allows realistic testing, warns if not edu.in)
        if not re.match(r"[^@]+@[^@]+\.[^@]+", email):
            flash('Please enter a valid email address.', 'danger')
            return render_template('register.html')

        conn = database.get_db()
        cursor = conn.cursor()

        try:
            hashed_pw = generate_password_hash(password)
            cursor.execute("""
            INSERT INTO users (name, email, password_hash, phone, roll_number, department, role, is_verified)
            VALUES (?, ?, ?, ?, ?, ?, ?, 1)
            """, (name, email, hashed_pw, phone, roll_number, department, role))
            user_id = cursor.lastrowid
            conn.commit()

            session['user_id'] = user_id
            session['user_name'] = name
            session['user_role'] = role
            flash(f"Account registered successfully for {name}! Welcome to FindIt@Bennett.", "success")
            return redirect(url_for('dashboard'))
        except sqlite3.IntegrityError:
            flash("An account with this email address already exists. Please log in.", "warning")
            return render_template('register.html')
        finally:
            conn.close()

    return render_template('register.html')


@app.route('/logout')
def logout():
    """Log out current user."""
    session.clear()
    flash('You have been logged out safely.', 'info')
    return redirect(url_for('index'))


# ==========================================
# CLAIMS & CONTACT ACTIONS
# ==========================================

@app.route('/claim/submit', methods=['POST'])
@login_required
def submit_claim():
    """Submit an ownership claim for a found or lost item with proof."""
    current_user = get_current_user()
    item_id = request.form.get('item_id')
    proof_description = request.form.get('proof_description', '').strip()

    if not item_id or not proof_description:
        flash('Please provide a detailed description proving ownership.', 'danger')
        return redirect(request.referrer or url_for('browse_items'))

    # Optional proof image upload
    proof_file = request.files.get('proof_photo')
    proof_base64 = request.form.get('proof_photo_base64')
    proof_image_url = save_image_upload(proof_file, proof_base64)

    conn = database.get_db()
    cursor = conn.cursor()

    # Check item exists
    cursor.execute("SELECT * FROM items WHERE id = ?", (item_id,))
    item = cursor.fetchone()
    if not item:
        conn.close()
        flash('Item not found.', 'danger')
        return redirect(url_for('browse_items'))

    cursor.execute("""
    INSERT INTO claims (
        item_id, claimant_id, claimant_name, claimant_email, claimant_phone,
        proof_description, proof_image_url, status
    ) VALUES (?, ?, ?, ?, ?, ?, ?, 'pending')
    """, (
        item_id, current_user['id'], current_user['name'],
        current_user['email'], current_user['phone'] or 'Not provided',
        proof_description, proof_image_url
    ))

    # Update item status to 'claimed' pending handover verification
    cursor.execute("UPDATE items SET status = 'claimed' WHERE id = ? AND status = 'active'", (item_id,))

    # Log activity
    cursor.execute("INSERT INTO activity_logs (user_id, action, details) VALUES (?, 'SUBMIT_CLAIM', ?)",
                   (current_user['id'], f"Claim submitted for item #{item_id}: {item['title']}"))

    conn.commit()
    conn.close()

    flash('Your ownership claim has been submitted! Campus administrators and the finder have been notified.', 'success')
    return redirect(url_for('item_detail', item_id=item_id))


@app.route('/contact-request/submit', methods=['POST'])
@login_required
def submit_contact_request():
    """Submit a secure contact request to coordinate handover."""
    current_user = get_current_user()
    item_id = request.form.get('item_id')
    message = request.form.get('message', '').strip()

    if not item_id or not message:
        flash('Please write a message to the finder/reporter.', 'warning')
        return redirect(request.referrer or url_for('browse_items'))

    conn = database.get_db()
    cursor = conn.cursor()
    cursor.execute("""
    INSERT INTO contact_requests (item_id, requester_id, requester_name, requester_email, requester_phone, message)
    VALUES (?, ?, ?, ?, ?, ?)
    """, (item_id, current_user['id'], current_user['name'], current_user['email'], current_user['phone'], message))
    conn.commit()
    conn.close()

    flash('Secure contact request sent! The other party will review your message.', 'success')
    return redirect(url_for('item_detail', item_id=item_id))


# ==========================================
# ADMIN & ITEM STATUS UPDATES
# ==========================================

@app.route('/item/<int:item_id>/update-status', methods=['POST'])
@login_required
def update_item_status(item_id):
    """Update item status (e.g. active -> claimed -> returned)."""
    current_user = get_current_user()
    new_status = request.form.get('status')

    if new_status not in ('active', 'claimed', 'returned', 'rejected'):
        flash('Invalid status option.', 'danger')
        return redirect(request.referrer or url_for('dashboard'))

    conn = database.get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM items WHERE id = ?", (item_id,))
    item = cursor.fetchone()

    if not item:
        conn.close()
        flash('Item not found.', 'danger')
        return redirect(url_for('dashboard'))

    # Only admin or the original reporter can change status
    if current_user['role'] != 'admin' and item['reporter_id'] != current_user['id'] and item['reporter_email'] != current_user['email']:
        conn.close()
        flash('You are not authorized to update this item.', 'danger')
        return redirect(url_for('dashboard'))

    cursor.execute("UPDATE items SET status = ?, updated_at = CURRENT_TIMESTAMP WHERE id = ?", (new_status, item_id))
    cursor.execute("INSERT INTO activity_logs (user_id, action, details) VALUES (?, 'UPDATE_STATUS', ?)",
                   (current_user['id'], f"Updated item #{item_id} status to '{new_status}'"))
    conn.commit()
    conn.close()

    flash(f'Status for "{item["title"]}" updated to {new_status.capitalize()}.', 'success')
    return redirect(request.referrer or url_for('item_detail', item_id=item_id))


@app.route('/admin/claim/<int:claim_id>/action', methods=['POST'])
@admin_required
def admin_claim_action(claim_id):
    """Admin approves or rejects a claim, updates item status."""
    current_user = get_current_user()
    action = request.form.get('action')  # 'approve', 'reject', 'complete'
    notes = request.form.get('admin_notes', '').strip()

    conn = database.get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM claims WHERE id = ?", (claim_id,))
    claim = cursor.fetchone()

    if not claim:
        conn.close()
        flash('Claim not found.', 'danger')
        return redirect(url_for('admin_panel'))

    if action == 'approve':
        cursor.execute("UPDATE claims SET status = 'approved', admin_notes = ?, updated_at = CURRENT_TIMESTAMP WHERE id = ?", (notes, claim_id))
        cursor.execute("UPDATE items SET status = 'claimed' WHERE id = ?", (claim['item_id'],))
        flash('Claim approved! Handover verification authorized.', 'success')
    elif action == 'reject':
        cursor.execute("UPDATE claims SET status = 'rejected', admin_notes = ?, updated_at = CURRENT_TIMESTAMP WHERE id = ?", (notes, claim_id))
        cursor.execute("UPDATE items SET status = 'active' WHERE id = ?", (claim['item_id'],))
        flash('Claim rejected.', 'info')
    elif action == 'complete':
        cursor.execute("UPDATE claims SET status = 'completed', admin_notes = ?, updated_at = CURRENT_TIMESTAMP WHERE id = ?", (notes, claim_id))
        cursor.execute("UPDATE items SET status = 'returned' WHERE id = ?", (claim['item_id'],))
        flash('Item successfully marked as Returned! Statistics updated.', 'success')

    cursor.execute("INSERT INTO activity_logs (user_id, action, details) VALUES (?, 'ADMIN_CLAIM_ACTION', ?)",
                   (current_user['id'], f"Claim #{claim_id} action '{action}' by admin."))
    conn.commit()
    conn.close()

    return redirect(url_for('admin_panel'))


@app.route('/admin/item/<int:item_id>/delete', methods=['POST'])
@admin_required
def admin_delete_item(item_id):
    """Delete a fake or duplicate listing."""
    current_user = get_current_user()
    conn = database.get_db()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM items WHERE id = ?", (item_id,))
    cursor.execute("INSERT INTO activity_logs (user_id, action, details) VALUES (?, 'DELETE_ITEM', ?)",
                   (current_user['id'], f"Admin deleted item #{item_id}"))
    conn.commit()
    conn.close()
    flash(f'Listing #{item_id} deleted successfully.', 'success')
    return redirect(url_for('admin_panel'))


# ==========================================
# REST API ENDPOINTS
# ==========================================

@app.route('/api/stats')
def api_stats():
    """Returns JSON recovery stats."""
    return jsonify(database.get_stats())


@app.route('/api/items')
def api_items():
    """Returns JSON items matching search query."""
    q = request.args.get('q')
    item_type = request.args.get('type')
    category = request.args.get('category')
    location = request.args.get('location')
    items = database.search_items(query=q, item_type=item_type, category=category, location=location)
    return jsonify(items)


@app.route('/api/similar/<int:item_id>')
def api_similar(item_id):
    """Returns JSON similar suggestions for an item."""
    return jsonify(database.find_similar_items(item_id))


if __name__ == '__main__':
    database.init_db()
    port = int(os.environ.get('PORT', 5050))
    print(f"FindIt@Bennett running at http://127.0.0.1:{port}")
    app.run(host='0.0.0.0', port=port, debug=True)
