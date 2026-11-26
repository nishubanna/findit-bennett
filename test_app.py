"""
Comprehensive automated tests for FindIt@Bennett.
Tests all endpoints, forms, photo uploads (file & base64), claims, auth, and admin actions.
"""

import os
import io
import json
import base64
from app import app
import database

def run_tests():
    print("========================================")
    print("Running FindIt@Bennett Integration Tests")
    print("========================================")

    # Initialize DB
    database.init_db()
    client = app.test_client()

    # Test 1: Homepage
    res = client.get('/')
    assert res.status_code == 200, f"Homepage failed with {res.status_code}"
    assert b"Lost Something on Campus?" in res.data
    assert b"Total Listings Reported" in res.data
    print("✓ Test 1 Passed: Homepage rendered successfully with live stats and hero.")

    # Test 2: Browse items
    res = client.get('/items')
    assert res.status_code == 200
    assert b"Campus Lost &amp; Found Registry" in res.data
    print("✓ Test 2 Passed: Browse listings page rendered.")

    # Test 3: Search filter for 'Dell'
    res = client.get('/items?q=Dell')
    assert res.status_code == 200
    assert b"Dell 65W" in res.data
    print("✓ Test 3 Passed: Search filter for 'Dell' matched correctly.")

    # Test 4: Empty search state
    res = client.get('/items?q=NonExistentGadgetXYZ999')
    assert res.status_code == 200
    assert b"No matching items found. You can submit a new report." in res.data
    print("✓ Test 4 Passed: Empty search state displayed exact required message.")

    # Test 5: Item Detail Page & Similar suggestions
    res = client.get('/item/1')
    assert res.status_code == 200
    assert b"Dell 65W USB-C Laptop Charger" in res.data
    assert b"Verified University Contact Protection" in res.data
    print("✓ Test 5 Passed: Item detail rendered with protected contact security box.")

    # Test 6: Report Lost Item with Gallery File Upload
    fake_img = (io.BytesIO(b"fake image data"), "test_gadget.jpg")
    res = client.post('/report-lost', data={
        'title': 'Sony WH-1000XM4 Noise Cancelling Headphones',
        'category': 'Electronics',
        'description': 'Silver-gray Sony over-ear headphones left on table in Library 2nd floor.',
        'location': 'Central Library',
        'date_lost_found': '2026-11-18',
        'time_lost_found': '10:30',
        'identifying_info': 'Left earcup has tiny sticker of anime character',
        'reporter_name': 'Test Student',
        'reporter_email': 'test.student@bennett.edu.in',
        'reporter_phone': '9876543210',
        'photo': fake_img
    }, follow_redirects=True)
    assert res.status_code == 200
    assert b"Sony WH-1000XM4" in res.data
    print("✓ Test 6 Passed: Report Lost item with file upload succeeded.")

    # Test 7: Report Found Item with Camera Base64 Image
    # 1x1 transparent png in base64
    tiny_base64 = "data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNk+M9QDwADhgGAWjR9awAAAABJRU5ErkJggg=="
    res = client.post('/report-found', data={
        'title': 'Casio G-Shock Matte Black Watch',
        'category': 'Accessories',
        'description': 'Found near swimming pool bleachers after morning practice.',
        'location': 'Swimming Pool & SAC',
        'date_lost_found': '2026-11-18',
        'time_lost_found': '08:15',
        'identifying_info': 'Inverted digital display with red accent ring',
        'current_holder_location': 'Deposited at Security Gate 1',
        'reporter_name': 'Coach Vikram',
        'reporter_email': 'vikram.coach@bennett.edu.in',
        'reporter_phone': '9811223344',
        'photo_base64': tiny_base64
    }, follow_redirects=True)
    assert res.status_code == 200
    assert b"Casio G-Shock" in res.data
    print("✓ Test 7 Passed: Report Found item with camera snapshot succeeded.")

    # Test 8: User Login (Student)
    res = client.post('/login', data={
        'email': 'aarav.mehta@bennett.edu.in',
        'password': 'student123'
    }, follow_redirects=True)
    assert res.status_code == 200
    assert b"Welcome, Aarav Mehta!" in res.data or b"Dashboard" in res.data
    print("✓ Test 8 Passed: Student login and session creation succeeded.")

    # Test 9: Submit Claim for Found Item (as logged-in student)
    # Item 2 is Tupperware bottle
    res = client.post('/claim/submit', data={
        'item_id': 2,
        'proof_description': 'The bottle has a tiny scratch on the flip cap and the BU marathon sticker was placed by me after the 10k run.'
    }, follow_redirects=True)
    assert res.status_code == 200
    assert b"Your ownership claim has been submitted!" in res.data
    print("✓ Test 9 Passed: Ownership claim submission succeeded.")

    # Test 10: Admin Login & Claim Approval
    client.get('/logout')
    res = client.post('/login', data={
        'email': 'admin@bennett.edu.in',
        'password': 'admin123'
    }, follow_redirects=True)
    assert res.status_code == 200
    assert b"Campus Security &amp; Admin Panel" in res.data
    print("✓ Test 10 Passed: Admin login and dashboard access succeeded.")

    # Test 11: Admin approves claim and marks item returned
    # Fetch claim id for item 2
    conn = database.get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT id FROM claims WHERE item_id = 2")
    claim_id = cursor.fetchone()['id']
    conn.close()

    res = client.post(f'/admin/claim/{claim_id}/action', data={
        'action': 'complete',
        'admin_notes': 'Physical verification confirmed at Security Gate 1. Handover complete.'
    }, follow_redirects=True)
    assert res.status_code == 200
    assert b"Item successfully marked as Returned!" in res.data
    print("✓ Test 11 Passed: Admin verified claim and marked item as Returned.")

    # Test 12: API endpoints
    res = client.get('/api/stats')
    assert res.status_code == 200
    stats_data = json.loads(res.data)
    assert 'total_listings' in stats_data
    assert stats_data['total_returned'] >= 2
    print(f"✓ Test 12 Passed: REST API /api/stats verified (Total returned: {stats_data['total_returned']}, Recovery: {stats_data['recovery_rate']}%).")

    # Test 13: SDG Page
    res = client.get('/about-sdg')
    assert res.status_code == 200
    assert b"Responsible Consumption &amp; Production" in res.data
    assert b"Sustainable Cities &amp; Campus Communities" in res.data
    print("✓ Test 13 Passed: SDG 11 & SDG 12 page rendered.")

    # Test 14: Web Development Course Mini-Project Report (2026FSWD100)
    res = client.get('/report')
    assert res.status_code == 200
    assert b"2026FSWD100" in res.data
    assert b"Problem Analysis" in res.data
    print("✓ Test 14 Passed: Web Development (2026FSWD100) Academic Report page rendered.")

    print("\n========================================")
    print("ALL 14 INTEGRATION TESTS PASSED PERFECTLY!")
    print("========================================")

if __name__ == '__main__':
    run_tests()
