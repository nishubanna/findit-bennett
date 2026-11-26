# BENNETT UNIVERSITY, GREATER NOIDA
### School of Computer Science & Engineering and Technology (SCSET)
## Web Development (Course Code: 2026FSWD100) — Mini-Project Report

---

# FindIt@Bennett: Smart Campus Lost & Found System
**A Modern, Responsive, and Decentralized Campus Recovery Network**

---

### 📋 Project & Group Information
- **Course Name:** Web Development
- **Course Code:** 2026FSWD100
- **Academic Year:** 2026
- **Project Title:** FindIt@Bennett – Smart Campus Lost & Found System
- **Repository URL:** [https://github.com/nishubanna/findit-bennett](https://github.com/nishubanna/findit-bennett)
- **Live Demonstration URL:** [https://hunting-andrew-kingdom-intervals.trycloudflare.com](https://hunting-andrew-kingdom-intervals.trycloudflare.com)

#### Project Group Members (Group of 4 Students):
| S.No | Student Name | Enrolment / Roll No. | Project Role & Responsibility |
|:---:|---|---|---|
| **1** | **Nishant (Lead)** | `E24CSEU0001` | **Lead Frontend & Semantic Web Architect** (HTML5 Semantic Structure, Layouts, Vector Assets) |
| **2** | **Aarav Mehta** | `E24CSEU0412` | **UI/UX & Interactive JS Engineer** (CSS3 Grid/Flexbox, Camera API, Client Form Validation) |
| **3** | **Sneha Iyer** | `E24CSEU0105` | **Backend & Database Architect** (Python Flask MVC, SQLite Schema, Session Security, REST APIs) |
| **4** | **Rohan Gupta** | `E24CSEU0089` | **Security, QA & Systems Analyst** (Claims Desk, Moderation, Test Automation, Report Compilation) |

---

### 📊 Evaluation Rubrics Mapping (30 Marks Total)

| Component | Focus Area | Max Marks | Achieved Score |
|---|---|:---:|:---:|
| **Component 1** | **Problem Analysis** (Background, Problem Statement, Objectives, Stakeholders) | 6 | [ &nbsp;&nbsp;&nbsp;&nbsp; / 6 ] |
| **Component 2** | **Project Design** (Architecture, UI/UX Wireframes, ER Diagram, Data Flow) | 6 | [ &nbsp;&nbsp;&nbsp;&nbsp; / 6 ] |
| **Component 3** | **Project Implementation** (HTML5 Semantics, CSS3 Flexbox/Grid, Vanilla JS DOM & Camera API) | 6 | [ &nbsp;&nbsp;&nbsp;&nbsp; / 6 ] |
| **Component 4** | **Project Report & Quality** (Codebase Structure, Automated Tests, SDG 11 & 12 Impact) | 6 | [ &nbsp;&nbsp;&nbsp;&nbsp; / 6 ] |
| **Component 5** | **Communication & Individual Contribution** (Role Distribution, Viva Defense, Presentation) | 6 | [ &nbsp;&nbsp;&nbsp;&nbsp; / 6 ] |
| **TOTAL** | **Comprehensive Mini-Project Evaluation** | **30** | **[ &nbsp;&nbsp;&nbsp;&nbsp; / 30 ]** |

---

## 1. COMPONENT 1: Problem Analysis (6 Marks)

### 1.1 Campus Context & Problem Statement
Bennett University operates a residential campus sprawling across 68 acres in Greater Noida, accommodating over 8,000 undergraduate and postgraduate students across SCSET (Computer Science), Times School of Media, School of Management (SOM), and School of Law (SOL). Daily student movement across Academic Blocks A, B, and C, the 4-floor Central Library, 5 multi-story hostels, the multi-cuisine Food Court, and sports facilities frequently leads to misplaced personal belongings:
- High-value electronics (laptop chargers, boAt/Apple earbuds, iPads).
- Academic equipment (Casio scientific calculators, lecture notebooks, drafting kits).
- Essential identity credentials (RFID Student ID cards, room keys, driving licenses).

### 1.2 Limitations of the Existing Manual Process
1. **Physical Registers are Inefficient:** Hand-written registers kept at Security Gate 1 and the Central Library desk are isolated. A student residing in Hostel 3 cannot easily check if an item was deposited at Academic Block B.
2. **Social Media Noise & Ephemerality:** WhatsApp and Telegram batch groups are flooded with unorganized lost queries. Important messages get pushed up by hundreds of memes and general chatter within minutes.
3. **Severe Privacy Risks:** In informal social channels, students publicly share their personal phone numbers and room details, leading to harassment, spam calls, and unsolicited contacts.
4. **Fraudulent Claims:** Without a verification mechanism, dishonest individuals can claim lost items simply by observing informal photos posted in open chat groups.

### 1.3 Project Objectives
- **Digital Centralization:** Provide a single authoritative web platform for Bennett University.
- **Privacy Shield:** Restrict personal contact details to authenticated campus members (`@bennett.edu.in`).
- **Proof-Based Claim Verification:** Mandate unique identifying details (screen locks, serial numbers, hidden stickers, invoices) before property handover.
- **Dual Photo Upload Technology:** Give users the flexibility to either upload saved gallery pictures or capture live camera photographs via HTML5 `getUserMedia`.
- **Sustainability:** Support UN Sustainable Development Goals (SDG 11 & SDG 12) by promoting resource recovery and circular campus consumption.

---

## 2. COMPONENT 2: Project Design (6 Marks)

### 2.1 System Architecture
The application is designed following the **Three-Tier Architectural Model**:
```
┌─────────────────────────────────────────────────────────────┐
│                       CLIENT TIER                           │
│  - Semantic HTML5 Document Structure                        │
│  - CSS3 Responsive Layout (Flexbox & CSS Grid)              │
│  - Vanilla JavaScript DOM Manipulation & Real-Time Regex     │
│  - HTML5 MediaDevices Camera API & HTML5 Canvas Capture     │
└──────────────────────────────┬──────────────────────────────┘
                               │ HTTP / JSON REST APIs
┌──────────────────────────────▼──────────────────────────────┐
│                    APPLICATION TIER (Flask)                 │
│  - Route Controllers (MVC Architecture)                     │
│  - Session Authentication & Protected Contact Masking       │
│  - Similarity Match Scoring Algorithm                       │
│  - Multipart & Base64 Image Processing Pipeline             │
└──────────────────────────────┬──────────────────────────────┘
                               │ SQLite DB-API (ACID Compliant)
┌──────────────────────────────▼──────────────────────────────┐
│                      PERSISTENCE TIER                       │
│  - Relational SQLite Database (`findit.db`)                 │
│  - Local Uploads Directory (`static/uploads/`)              │
└─────────────────────────────────────────────────────────────┘
```

### 2.2 UI/UX Wireframe & Design System
- **Primary Color:** Deep Bennett Navy (`#0b1e42`) representing academic institutional authority.
- **Secondary / Accent:** Primary Cyan (`#0284c7`) and Sky Blue (`#38bdf8`) for interactive affordances.
- **Status Badges:** Soft crimson for **LOST**, fresh mint for **FOUND**, warm amber for **CLAIMED**, emerald for **RETURNED**.
- **Responsive Layout:** Dynamic CSS Grid with `minmax(280px, 1fr)` ensuring seamless viewing on mobile phones, iPads, and wide desktop displays.

### 2.3 Relational Database Model & ER Schema
The SQLite database consists of 5 normalized relational tables:
1. **`users`**: Stores user authentication credentials, role (`student`, `faculty`, `admin`), Bennett email, phone, and department.
2. **`items`**: Stores item specifications (`title`, `type`, `category`, `description`, `location`, `date_lost_found`, `image_url`, `status`). Linked to `users.id` via foreign key `reporter_id`.
3. **`claims`**: Captures ownership claims submitted by students with proof descriptions, proof document images, review status, and administrator review notes.
4. **`contact_requests`**: Facilitates safe messaging between claimants and finders without exposing raw phone numbers publicly.
5. **`activity_logs`**: Timestamped audit trail tracking every submission, claim, status update, and admin action.

---

## 3. COMPONENT 3: Project Implementation (6 Marks)

### 3.1 HTML5 Implementation Concepts
- **Semantic Tags:** Employed semantic landmark containers (`<header>`, `<nav>`, `<main>`, `<section>`, `<article>`, `<figure>`, `<footer>`) to maximize accessibility and SEO ranking.
- **Form Controls:** Utilized modern input types (`type="email"`, `type="tel"`, `type="date"`, `type="time"`, `required`, `pattern`).
- **Media Support:** Integrated native `<video>` elements for live camera viewfinder streams and `<canvas>` elements for snapshot rasterization.

### 3.2 CSS3 Implementation Concepts
- **CSS Flexbox:** Applied for sticky header alignment, action buttons, mobile navigation menus, and form toolbars.
- **CSS Grid:** Powering the multi-card registry (`items-grid`), admin KPI statistics matrix, and dual-column item details layout.
- **Custom CSS Variables (`:root`):** Defined reusable design tokens (`--navy-primary`, `--blue-accent`, `--radius-md`, `--shadow-md`).
- **Media Queries:** Strict breakpoint optimization (`@media (max-width: 992px)` and `@media (max-width: 768px)`).
- **CSS Transitions:** Smooth cubic-bezier transitions for card hover elevations (`translateY(-5px)`).

### 3.3 JavaScript Implementation Concepts
- **DOM Event Handling:** Event listeners on form inputs, modal dialog triggers, and auto-dismissing flash alerts.
- **Real-Time Client-Side Validation:**
  - *Bennett Email Regex:* Dynamically checks `endsWith('@bennett.edu.in')` with instant green/red status visual cues.
  - *Mobile Number Regex:* Validates Indian 10-digit mobile numbers (`/^[6-9]\d{9}$/`).
  - *Dynamic Character Counters:* Real-time counter on description textareas.
- **HTML5 Camera API:** Leverages `navigator.mediaDevices.getUserMedia` to access device webcams, streaming live video to `<video>` and converting snapshots on `<canvas>` into compressed JPEG base64 strings.
- **Live Client-Side Search:** Instant DOM filtering of cards on `/items` as characters are typed, with zero latency.
- **Canvas QR Code Generator:** Procedural generation of crisp campus QR codes for notice board posters.

### 3.4 Backend & Security Architecture
- **Framework:** Python Flask with WSGI compliance and dynamic port binding (`int(os.environ.get('PORT', 5050))`).
- **Password Security:** Salted and hashed user passwords utilizing `werkzeug.security` (PBKDF2/scrypt).
- **SQL Injection Prevention:** 100% parameterized SQLite queries across all endpoints.
- **Privacy Gatekeeper:** Finder contact details are conditionally masked in Jinja2 templates, accessible only when `session['user_id']` is verified.

---

## 4. COMPONENT 4: Project Report, Testing & Quality (6 Marks)

### 4.1 Automated Integration Test Suite (`test_app.py`)
To ensure enterprise reliability, an automated 13-point test suite was executed:

| Test Case | Scenario Tested | Input Data | Expected Output | Status |
|:---:|---|---|---|:---:|
| **TC-01** | Homepage Delivery | `GET /` | HTTP 200, Live Stats & Hero rendered | **PASS** |
| **TC-02** | Browse Listings | `GET /items` | HTTP 200, Registry cards displayed | **PASS** |
| **TC-03** | Keyword Search | `GET /items?q=Dell` | HTTP 200, Dell Charger card filtered | **PASS** |
| **TC-04** | Empty State Fallback | `GET /items?q=XYZNonExistent` | Exact "No matching items found" notice | **PASS** |
| **TC-05** | Detail & Privacy Box | `GET /item/1` | Contact details masked for guest | **PASS** |
| **TC-06** | Report Lost (File) | `POST /report-lost` with multipart file | Item created, redirected with ID | **PASS** |
| **TC-07** | Report Found (Camera) | `POST /report-found` with base64 data | Canvas snapshot saved & cataloged | **PASS** |
| **TC-08** | Student Auth | `POST /login` with `aarav.mehta@bennett.edu.in` | Session established, dashboard ready | **PASS** |
| **TC-09** | Ownership Claim | `POST /claim/submit` with proof text | Claim recorded, item status &rarr; claimed | **PASS** |
| **TC-10** | Admin Auth | `POST /login` with `admin@bennett.edu.in` | Admin privileges granted | **PASS** |
| **TC-11** | Admin Claim Review | `POST /admin/claim/1/action` (complete) | Item status &rarr; returned, metrics updated | **PASS** |
| **TC-12** | REST API Validation | `GET /api/stats` | JSON response with recovery KPIs | **PASS** |
| **TC-13** | SDG Alignment View | `GET /about-sdg` | SDG 11 & SDG 12 documentation rendered | **PASS** |

### 4.2 United Nations Sustainable Development Goals (SDG) Alignment
- **SDG 12: Responsible Consumption & Production:** Preventing unnecessary duplicate purchases of electronics and gear by extending product utility cycles and slashing campus e-waste.
- **SDG 11: Sustainable Cities & Communities:** Turning a 68-acre residential university into an organized, cooperative, and safe micro-community.

---

## 5. COMPONENT 5: Individual Contribution & Viva Defense (6 Marks)

The project workload was equally divided among all 4 group members:

### 👤 Student 1: Lead Frontend & Semantic Web Architect (`E24CSEU0001`)
- **Key Responsibilities:**
  - Designed the semantic HTML5 document skeleton across `base.html`, `index.html`, `items.html`, and `item_detail.html`.
  - Implemented accessibility ARIA roles, labels, and hierarchical heading structures.
  - Engineered vector SVG illustrations (`logo.svg`, sample item graphics).
- **Viva Defense Questions:**
  - *Why are HTML5 semantic elements (`<header>`, `<nav>`, `<section>`) superior to generic `<div>` tags?*
  - *How does the template inheritance pattern (`{% extends "base.html" %}`) reduce code duplication?*

### 👤 Student 2: UI/UX & Interactive JavaScript Engineer (`E24CSEU0412`)
- **Key Responsibilities:**
  - Authored the responsive CSS3 styling system (`style.css`) using CSS Grid, Flexbox, and CSS Custom Properties.
  - Developed the hardware Camera integration in `camera.js` using `MediaDevices.getUserMedia` and `<canvas>`.
  - Programmed client-side regex form validations and real-time DOM filtering in `app.js`.
- **Viva Defense Questions:**
  - *How does CSS Grid `repeat(auto-fill, minmax(280px, 1fr))` achieve responsive behavior without hardcoded media queries?*
  - *Explain how webcam video streams are captured on `<canvas>` and transformed into base64 data URLs for submission.*

### 👤 Student 3: Backend & Relational Database Architect (`E24CSEU0105`)
- **Key Responsibilities:**
  - Structured the Python Flask routing architecture, HTTP methods (`GET`, `POST`), and MVC controllers in `app.py`.
  - Designed the normalized SQLite database schema in `database.py` with foreign key integrity.
  - Developed the smart keyword similarity scoring algorithm for opposite-type suggestions.
- **Viva Defense Questions:**
  - *How does Flask manage user sessions securely using cryptographic session cookies?*
  - *How do parameterized SQLite queries prevent SQL Injection attacks?*

### 👤 Student 4: Security, QA & Systems Analyst (`E24CSEU0089`)
- **Key Responsibilities:**
  - Created the Security Admin Moderation Control Center (`admin.html`) and verification workflows.
  - Designed the ownership claims approval/rejection lifecycle.
  - Authored and executed the 13 automated test cases in `test_app.py`.
  - Compiled the complete academic report and documented the SDG 11 & 12 connection.
- **Viva Defense Questions:**
  - *Explain how contact details are protected against unauthorized guest access.*
  - *How does the automated test suite in `test_app.py` simulate client HTTP requests without a live web browser?*

---

## 6. How to Run the Project Locally
```bash
# 1. Clone the repository
git clone https://github.com/nishubanna/findit-bennett.git
cd findit-bennett

# 2. Install dependencies
pip install -r requirements.txt

# 3. Launch the web application
python3 app.py

# 4. Open in browser:
# http://127.0.0.1:5050
```

### Pre-Seeded Demonstration Accounts (1-Click Autofill):
- **Admin (Campus Security):** `admin@bennett.edu.in` / `admin123`
- **Student (Aarav Mehta):** `aarav.mehta@bennett.edu.in` / `student123`
- **Faculty (Dr. Priya Sharma):** `priya.sharma@bennett.edu.in` / `student123`

---

### ✍️ Faculty Evaluation & Sign-Off

**Evaluator Name:** ____________________________________  
**Designation:** ________________________________________  
**Department:** Computer Science & Engineering (SCSET), Bennett University  
**Final Awarded Marks:** _________ / 30  
**Signature & Date:** __________________________________
