# FindIt@Bennett – Smart Campus Lost & Found System
**Bennett University, Greater Noida** | *BU100 / TREP Semester 1 Project*

---

## 📌 Executive Summary
**FindIt@Bennett** is a modern, responsive, full-stack campus lost and found web application tailored specifically for the **Bennett University (Times Group)** campus in Greater Noida. It provides an institutional registry where students, faculty, and security personnel can report missing belongings, register found items with photo verification, search listings across campus zones, and securely coordinate handovers.

---

## 🌟 Key Features

### 1. Modern University Identity & Responsive UI
- **Bennett Colors:** Navy blue (`#0b1e42`), light sky blue (`#0284c7`, `#38bdf8`), and crisp white.
- Mobile, tablet, and desktop responsive layout with smooth transitions and status badges.
- Official **FindIt@Bennett** logo and branding.

### 2. Homepage & Real-Time Statistics
- **Hero Banner:** *"Lost Something on Campus? Let's Find It!"*
- Prominent quick search bar.
- Two main CTA buttons: **Report Lost Item** & **Report Found Item**.
- Category selector for all 8 required categories.
- Real-time statistics counters:
  - Total Listings Reported
  - Items Found & Safeguarded
  - Items Successfully Returned
  - Campus Recovery Rate (%)
- Bennett Campus Zones guide (Academic Blocks A/B/C, Central Library, Hostels, Cafeteria, Sports Complex, Security Gate 1).
- SDG 11 & SDG 12 sustainability highlights.

### 3. Dual Photo Upload Options (Camera + Gallery)
Both **Report Lost** and **Report Found** forms provide two options:
1. 📸 **Take Photo:** Directly accesses the device camera/webcam via HTML5 `MediaDevices.getUserMedia` with a live viewfinder, capture shutter, and canvas snapshot conversion.
2. 📁 **Choose from Gallery:** Standard file picker and drag-and-drop zone with instant thumbnail preview and remove/replace controls.

### 4. Search and Multi-Criteria Filtering
- Real-time search by item title, description, or keyword.
- Separate tabs/filters for **Lost Items** and **Found Items**.
- Category filters: Electronics, Books, Bags, Accessories, ID Cards, Clothing, Stationery, Others.
- Specific campus location filter (Academic Blocks, Library, Cafeteria, Hostels, Sports Complex, Gate 1).
- Date filters: Today, Past 7 Days, Past 30 Days, All Time.
- Status filters: Active, Claimed, Returned.
- Sort: Newest first, Oldest first.
- Empty search state: *"No matching items found. You can submit a new report."* with direct action buttons.

### 5. Detailed Product View & Privacy Protection
- High-resolution product photograph and full description.
- Last-seen / found location and timestamp.
- **Privacy & Anti-Theft Guard:** Phone numbers and email addresses are hidden from public/unauthenticated visitors to prevent fraud. Only verified Bennett University logged-in accounts can access contact details or initiate claims.
- **Smart Item Suggestions:** Matching opposite-type listings based on keyword and category overlap.

### 6. Ownership Claim & Secure Handover Verification
- Claimants submit detailed proof of ownership (lock code, internal contents, purchase receipts, photos).
- Multi-step status lifecycle: `Active` &rarr; `Claimed` &rarr; `Returned`.
- Security-monitored campus handover recommendations (Security Gate 1, Central Library Desk).

### 7. User Authentication & Personal Dashboard
- Student & faculty registration with Bennett email validation.
- Personal dashboard featuring:
  - **My Lost Reports** (manage status, mark found).
  - **My Found Reports** (review incoming claims).
  - **My Claim Requests** (live review tracking: Pending, Approved, Returned).

### 8. Campus Administrator Control Center (`/admin`)
- Accessible to admin accounts (`admin@bennett.edu.in`).
- Real-time system KPIs (Total users, Lost reports, Found reports, Returns, Pending claims).
- **Ownership Claims Verification Desk:** Review submitted proof, approve/reject claims, authorize handover.
- **Listing Moderation:** Approve, edit status, or delete fake/duplicate reports.
- **User Directory:** View all registered accounts and roles.
- **Activity & Security Audit Log:** Complete timestamped audit trail of all campus transactions.

### 9. UN Sustainable Development Goals (SDG)
- **SDG 12 (Responsible Consumption & Production):** Prevents e-waste and unnecessary replacement purchases by boosting product reuse.
- **SDG 11 (Sustainable Cities & Campus Communities):** Enhances social trust and campus safety across Bennett University's residential ecosystem.

### 10. Printable Campus QR Poster
- One-click **QR Poster** button generating a high-contrast QR code for student notice boards and library desks.

---

## 🛠️ Technology Stack
- **Backend:** Python 3 + Flask 3.1
- **Database:** SQLite3 (`findit.db`) with foreign key constraints and auto-seeding
- **Frontend:** Semantic HTML5, CSS3 (Custom Responsive Bennett University Theme), Vanilla JavaScript
- **Security:** Werkzeug password hashing (scrypt/pbkdf2), session cookies, input sanitization
- **Storage:** Local static uploads directory with MIME validation

---

## 🚀 Quick Start Guide

### 1. Requirements
- Python 3.8+ (tested on Python 3.15)
- Flask and Werkzeug:
```bash
pip install flask werkzeug
```

### 2. Start the Application
Run from the project folder:
```bash
cd /Users/nishant/.gemini/antigravity/scratch/findit-bennett
python3 app.py
```
Open your browser and navigate to:
```
http://127.0.0.1:5050
```

---

## 🔑 Pre-Seeded Demonstration Accounts

For effortless presentation and testing, the login page (`/login`) includes **1-click autofill buttons**:

| Role | University Email | Password | Details |
|---|---|---|---|
| **Campus Admin** | `admin@bennett.edu.in` | `admin123` | Campus Security & Proctor Office (full admin access) |
| **Student** | `aarav.mehta@bennett.edu.in` | `student123` | B.Tech CSE (has reported lost charger) |
| **Faculty** | `priya.sharma@bennett.edu.in` | `student123` | CSE Department (reported found earbuds) |

---

## 📦 Pre-Loaded Campus Demonstration Data
The database is pre-seeded with realistic Bennett University campus items:
1. **Dell 65W USB-C Laptop Charger** (Lost in Academic Block B - Lab 102)
2. **Tupperware Aquasafe Water Bottle** (Found in Central Library, 2nd Floor)
3. **Black Wildcraft Laptop Backpack** (Lost in Cafeteria / Food Court)
4. **boAt Airdopes 141 Wireless Earbuds** (Found in Sports Complex Badminton Court)
5. **Bennett University Student RFID Card** (Found at Security Gate 1)
6. **Casio fx-991EX Scientific Calculator** (Lost in Academic Block C Auditorium)
7. **Apple iPhone 13 Starlight** (Found in Academic Block A Atrium, Claim in progress)
8. **Navy Blue Bennett Varsity Hoodie** (Lost at Sports Complex, marked Returned)
9. **Engineering Mathematics Spiral Notebook** (Found in Academic Block A, Room 204)

---

## 🧪 Running Automated Tests
Run the comprehensive 13-test integration suite:
```bash
python3 test_app.py
```
Expected output:
```
ALL 13 INTEGRATION TESTS PASSED PERFECTLY!
```
