# SecureCloud Pro - System Architecture Diagram

## Copy this to PowerPoint/Draw.io to create visual diagram

---

## Architecture Diagram (Text Format)

```
┌─────────────────────────────────────────────────────────────────────┐
│                          USER INTERFACE LAYER                        │
│                         (Frontend - Browser)                         │
├─────────────────────────────────────────────────────────────────────┤
│                                                                       │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐              │
│  │   Login/     │  │  Dashboard   │  │  AI Monitor  │              │
│  │  Register    │  │  File Upload │  │   Dashboard  │              │
│  │   (OTP)      │  │  File List   │  │   Alerts     │              │
│  └──────────────┘  └──────────────┘  └──────────────┘              │
│                                                                       │
│  Technologies: HTML5, CSS3, JavaScript, Feather Icons                │
│                                                                       │
└───────────────────────────────┬─────────────────────────────────────┘
                                │
                          HTTP/HTTPS
                          JSON API
                                │
┌───────────────────────────────▼─────────────────────────────────────┐
│                        APPLICATION LAYER                             │
│                      (Backend - Flask Server)                        │
├─────────────────────────────────────────────────────────────────────┤
│                                                                       │
│  ┌────────────────────────────────────────────────────────┐         │
│  │              app.py (Main Server)                      │         │
│  │  • User Authentication (JWT)                           │         │
│  │  • API Routes (/register, /login, /upload, etc.)      │         │
│  │  • Request Handling                                    │         │
│  └────────────────────────────────────────────────────────┘         │
│                           │                                          │
│         ┌─────────────────┼─────────────────┬──────────────┐        │
│         │                 │                 │              │        │
│  ┌──────▼──────┐  ┌──────▼──────┐  ┌──────▼──────┐  ┌────▼─────┐  │
│  │  storage.py │  │ ai_module.py│  │ai_summarizer│  │database.py│  │
│  │             │  │             │  │    .py      │  │           │  │
│  │ • File      │  │ • Activity  │  │ • PDF Text  │  │ • MongoDB │  │
│  │   Encrypt   │  │   Monitor   │  │   Extract   │  │   Connect │  │
│  │ • User Mgmt │  │ • Anomaly   │  │ • Gemini AI │  │ • Cloud   │  │
│  │ • Email OTP │  │   Detection │  │   Summary   │  │   Sync    │  │
│  └─────────────┘  └─────────────┘  └─────────────┘  └───────────┘  │
│                                                                       │
│  Technologies: Python, Flask, JWT, Werkzeug, Cryptography            │
│                                                                       │
└───────────────────────────────┬─────────────────────────────────────┘
                                │
                          Read/Write
                                │
┌───────────────────────────────▼─────────────────────────────────────┐
│                          DATA LAYER                                  │
│                    (Storage & Database)                              │
├─────────────────────────────────────────────────────────────────────┤
│                                                                       │
│  ┌─────────────────────┐              ┌──────────────────────┐      │
│  │   CLOUD DATABASE    │              │   LOCAL STORAGE      │      │
│  │   MongoDB Atlas     │◄────Sync────►│   JSON Files         │      │
│  ├─────────────────────┤              ├──────────────────────┤      │
│  │ • users             │              │ • db/users.json      │      │
│  │ • files             │              │ • db/files.json      │      │
│  │ • folders           │              │ • db/folders.json    │      │
│  │ • activity_log      │              │ • db/otp.json        │      │
│  │ • access_log        │              │ • db/access_log.json │      │
│  │ • shares            │              │ • db/activity_log.json│     │
│  │ • otp               │              │ • db/shares.json     │      │
│  │ • sent_alerts       │              │ • db/sent_alerts.json│      │
│  └─────────────────────┘              └──────────────────────┘      │
│                                                                       │
│  ┌─────────────────────┐              ┌──────────────────────┐      │
│  │  ENCRYPTED FILES    │              │  ENCRYPTION KEYS     │      │
│  │  local_store/       │              │  db/secret.key       │      │
│  ├─────────────────────┤              ├──────────────────────┤      │
│  │ • Encrypted uploads │              │ • Fernet key         │      │
│  │ • AES-256 format    │              │ • Auto-generated     │      │
│  └─────────────────────┘              └──────────────────────┘      │
│                                                                       │
│  Technologies: MongoDB, PyMongo, JSON, Fernet (Cryptography)         │
│                                                                       │
└─────────────────────────────────────────────────────────────────────┘


┌─────────────────────────────────────────────────────────────────────┐
│                      EXTERNAL SERVICES                               │
├─────────────────────────────────────────────────────────────────────┤
│                                                                       │
│  ┌──────────────────┐  ┌──────────────────┐  ┌──────────────────┐  │
│  │   Gmail SMTP     │  │  Google Gemini   │  │  MongoDB Atlas   │  │
│  │   Server         │  │      AI API      │  │   Cloud Server   │  │
│  ├──────────────────┤  ├──────────────────┤  ├──────────────────┤  │
│  │ • Sends OTP      │  │ • Document       │  │ • Database       │  │
│  │ • Security       │  │   Summarization  │  │   Hosting        │  │
│  │   Alerts         │  │ • Text Analysis  │  │ • Auto Backup    │  │
│  │ • Share Notif.   │  │                  │  │ • Scalability    │  │
│  └──────────────────┘  └──────────────────┘  └──────────────────┘  │
│                                                                       │
│  API Keys: EMAIL_USER, EMAIL_PASS, GEMINI_API_KEY, MONGODB_URI      │
│                                                                       │
└─────────────────────────────────────────────────────────────────────┘
```

---

## Data Flow Diagram

### User Registration Flow:
```
User → Frontend → /api/register → app.py → storage.py
                                              ↓
                                     Generate OTP
                                              ↓
                                     Save to db/otp.json
                                              ↓
                                     Send Email (SMTP)
                                              ↓
User ← Email with OTP ← Gmail Server ← storage.py
```

### File Upload Flow:
```
User → Select File → Frontend → /api/upload → app.py
                                                 ↓
                                         storage.py
                                                 ↓
                                    Encrypt (AES-256)
                                                 ↓
                                  Save to local_store/
                                                 ↓
                                   Save metadata to:
                                   - MongoDB Atlas
                                   - db/files.json
                                                 ↓
                                   AI Summarization
                                   (if PDF/TXT)
                                                 ↓
User ← Success Response ← app.py ← storage.py
```

### AI Monitoring Flow:
```
User Activity → app.py → ai_module.py → record_activity()
                                              ↓
                                    db/activity_log.json
                                              ↓
                              Analyze patterns (every 5 min)
                                              ↓
                              Isolation Forest Algorithm
                                              ↓
                              Detect Anomalies (-1 score)
                                              ↓
                              Generate Alert
                                              ↓
                              Save to db/sent_alerts.json
                                              ↓
User ← Alert on Dashboard ← Frontend ← /api/get-anomalies
```

### File Download Flow:
```
User → Click Download → /api/download/:id → app.py
                                              ↓
                                      storage.py
                                              ↓
                              Find file in local_store/
                                              ↓
                              Decrypt (Fernet key)
                                              ↓
                              Log access (access_log.json)
                                              ↓
User ← Decrypted File ← app.py ← storage.py
```

---

## Component Responsibilities

### Frontend (index.html)
- User interface rendering
- Form validation
- API calls to backend
- Display data (files, folders, stats)
- Handle user interactions

### Backend (app.py)
- Route handling (/api/*)
- Request validation
- JWT token generation/verification
- Coordinate between modules
- Response formatting

### Storage Module (storage.py)
- File encryption/decryption (Fernet)
- User management (CRUD)
- OTP generation/verification
- Email sending (SMTP)
- Metadata management
- Access logging

### AI Module (ai_module.py)
- Activity tracking
- Anomaly detection (Isolation Forest)
- Pattern analysis
- Alert generation
- User behavior monitoring

### AI Summarizer (ai_summarizer.py)
- PDF text extraction (PyPDF2)
- Text file reading
- Google Gemini AI integration
- Summary generation
- Document analysis

### Database Module (database.py)
- MongoDB Atlas connection
- Cloud sync operations
- JSON fallback handling
- Connection pool management
- Error handling

---

## Security Flow

```
┌─────────────────────────────────────────────┐
│         SECURITY LAYERS                     │
├─────────────────────────────────────────────┤
│                                             │
│  Layer 1: Authentication                    │
│  ├─ Registration with Email                │
│  ├─ OTP Verification (2FA)                 │
│  └─ JWT Token (Session)                    │
│                                             │
│  Layer 2: Password Security                 │
│  ├─ Werkzeug Password Hashing              │
│  └─ Never store plain text                 │
│                                             │
│  Layer 3: File Encryption                   │
│  ├─ AES-256 Encryption                     │
│  ├─ Fernet Key Management                  │
│  └─ Encrypted Storage                      │
│                                             │
│  Layer 4: AI Monitoring                     │
│  ├─ Activity Logging                       │
│  ├─ Anomaly Detection                      │
│  └─ Real-time Alerts                       │
│                                             │
│  Layer 5: Access Control                    │
│  ├─ JWT Verification                       │
│  ├─ User-specific files                    │
│  └─ Share permissions                      │
│                                             │
└─────────────────────────────────────────────┘
```

---

## Technology Stack Summary

```
┌─────────────────────────────────────────────┐
│  FRONTEND                                   │
│  • HTML5, CSS3, JavaScript                  │
│  • Feather Icons                            │
│  • Dark Theme with Glassmorphism            │
└─────────────────────────────────────────────┘
                    ↓
┌─────────────────────────────────────────────┐
│  BACKEND                                    │
│  • Python 3.x                               │
│  • Flask (Web Framework)                    │
│  • JWT (Authentication)                     │
│  • Werkzeug (Security)                      │
└─────────────────────────────────────────────┘
                    ↓
┌─────────────────────────────────────────────┐
│  DATABASE                                   │
│  • MongoDB Atlas (Cloud)                    │
│  • PyMongo (Connector)                      │
│  • JSON (Local Backup)                      │
└─────────────────────────────────────────────┘
                    ↓
┌─────────────────────────────────────────────┐
│  AI & ANALYTICS                             │
│  • scikit-learn (Isolation Forest)          │
│  • pandas, numpy                            │
│  • Google Gemini AI                         │
│  • PyPDF2                                   │
└─────────────────────────────────────────────┘
                    ↓
┌─────────────────────────────────────────────┐
│  SECURITY                                   │
│  • Cryptography (Fernet, AES-256)           │
│  • Password Hashing                         │
│  • SMTP (Email OTP)                         │
└─────────────────────────────────────────────┘
```

---

## How to Create Visual Diagram

### Option 1: PowerPoint
1. Open PowerPoint
2. Use Shapes → Rectangles for boxes
3. Use Arrows for connections
4. Copy text from above diagrams
5. Add colors (Dark blue for frontend, Purple for backend, Green for database)

### Option 2: Draw.io (Free)
1. Go to https://app.diagrams.net/
2. Use "Rectangle" shapes
3. Use "Arrow" connectors
4. Copy text from above
5. Export as PNG/JPG

### Option 3: Canva (Easy)
1. Go to Canva.com
2. Search "System Architecture" templates
3. Customize with your project details
4. Download as image

### Suggested Colors:
- **Frontend (UI)**: Light Blue (#3B82F6)
- **Backend (Server)**: Purple (#8B5CF6)
- **Database**: Green (#10B981)
- **AI Services**: Orange (#F59E0B)
- **External Services**: Gray (#6B7280)
- **Security**: Red (#EF4444)

---

## Quick Visual Reference

```
USER
  │
  ▼
[BROWSER] ──────────────► Frontend (HTML/CSS/JS)
  │
  │ HTTP API
  ▼
[FLASK SERVER] ─────────► Backend (Python)
  │                        ├─ app.py
  │                        ├─ storage.py
  │                        ├─ ai_module.py
  │                        ├─ ai_summarizer.py
  │                        └─ database.py
  │
  ├──────────────┬─────────────┬──────────────┐
  ▼              ▼             ▼              ▼
[MongoDB]  [JSON Files]  [Encrypted]   [External]
 Atlas      Backup        Storage       Services
            db/*.json     local_store/  (Gmail, Gemini)
```

---

**Use this document to create your visual architecture diagram in PowerPoint or any design tool!**
