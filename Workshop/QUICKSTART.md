# Quick Start Guide

## Step 1: Setup Oracle Database

Make sure Oracle Database is installed and running. You'll need:
- Username
- Password
- DSN (e.g., localhost:1521/XEPDB1)

## Step 2: Configure Environment

1. Copy `.env.example` to `.env`
2. Edit `.env` with your Oracle credentials

```bash
cp .env.example .env
# Edit .env with your favorite editor
```

## Step 3: Install Dependencies

```bash
cd backend
pip install -r requirements.txt
```

## Step 4: Initialize Database

```bash
cd backend
python config/database.py
```

## Step 5: Start Backend

**Windows:**
```bash
start_backend.bat
```

**Linux/Mac:**
```bash
chmod +x start_backend.sh
./start_backend.sh
```

Or manually:
```bash
cd backend
python app.py
```

## Step 6: Create Admin User

Open a new terminal and run:

```bash
curl -X POST http://localhost:5000/api/auth/register \
  -H "Content-Type: application/json" \
  -d "{\"username\": \"admin\", \"password\": \"admin123\"}"
```

**Windows PowerShell:**
```powershell
Invoke-WebRequest -Uri http://localhost:5000/api/auth/register -Method POST -Headers @{"Content-Type"="application/json"} -Body '{"username": "admin", "password": "admin123"}'
```

## Step 7: Start Frontend

**Windows:**
```bash
start_frontend.bat
```

**Linux/Mac:**
```bash
chmod +x start_frontend.sh
./start_frontend.sh
```

Or manually:
```bash
cd frontend
python -m http.server 8000
```

## Step 8: Access Application

Open your browser and go to:
- Login: http://localhost:8000/login.html
- Username: admin
- Password: admin123

## Troubleshooting

### Oracle Connection Error
- Verify Oracle is running
- Check credentials in `.env`
- Test connection with SQL Developer

### Module Not Found
```bash
cd backend
pip install -r requirements.txt
```

### Port Already in Use
- Backend: Change PORT in `.env`
- Frontend: Use different port `python -m http.server 3000`

## Architecture Overview

```
┌─────────────┐         ┌─────────────┐         ┌─────────────┐
│  Frontend   │ ◄─────► │   Backend   │ ◄─────► │   Oracle    │
│  (HTML/JS)  │  REST   │   (Flask)   │   SQL   │  Database   │
└─────────────┘   API   └─────────────┘         └─────────────┘
```

## Default Login

- Username: `admin`
- Password: `admin123`

## API Base URL

`http://localhost:5000/api`

## Need Help?

Check the full README.md for detailed documentation.
