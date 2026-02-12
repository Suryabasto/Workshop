# 🔌 Frontend-Backend Integration Guide
## Employee Management System

This document explains how the frontend and backend are integrated and how they communicate.

---

## Architecture Overview

```
┌─────────────────────┐         ┌─────────────────────┐         ┌─────────────────────┐
│   Frontend (HTML)   │ ◄─────► │  Backend (Flask)    │ ◄─────► │  Oracle Database    │
│   Port: 8000        │  HTTP   │  Port: 5000         │   SQL   │                     │
│                     │  REST   │                     │         │                     │
│  - login.html       │   API   │  - Auth Routes      │         │  - USERS table      │
│  - dashboard.html   │         │  - Employee Routes  │         │  - EMPLOYEES table  │
│  - index.html       │         │  - Controllers      │         │                     │
└─────────────────────┘         └─────────────────────┘         └─────────────────────┘
```

---

## Integration Points

### 1. API Base URL Configuration

**File:** [frontend/js/api.js](frontend/js/api.js) (Line 2)

```javascript
const API_BASE_URL = 'http://localhost:5000/api';
```

This constant defines where the frontend sends all API requests.

### 2. CORS Configuration

**File:** [backend/app.py](backend/app.py) (Line 21)

```python
CORS(app, resources={r"/api/*": {"origins": "*"}})
```

Allows the frontend (running on port 8000) to make requests to the backend (running on port 5000).

### 3. Authentication Flow

#### Login Process:

```
Frontend (login.html) → Backend (/api/auth/login) → Database
         ↓                       ↓
    Store JWT Token       Verify Credentials
         ↓                       ↓
    Redirect to            Return JWT Token
    Dashboard
```

**Frontend Code:** [frontend/js/auth.js](frontend/js/auth.js)
```javascript
const response = await authAPI.login({ username, password });
setToken(response.token);  // Store in localStorage
setUser(response.user);
window.location.href = 'dashboard.html';
```

**Backend Code:** [backend/controllers/auth_controller.py](backend/controllers/auth_controller.py)
```python
token = jwt.encode({
    'user_id': user['id'],
    'username': user['username'],
    'exp': expiration
}, self.jwt_secret, algorithm='HS256')

return {'token': token, 'user': {...}}
```

---

## API Endpoints & Frontend Integration

### Authentication Endpoints

| Endpoint | Method | Frontend File | Function |
|----------|--------|---------------|----------|
| `/api/auth/login` | POST | auth.js | `authAPI.login()` |
| `/api/auth/logout` | POST | api.js | `authAPI.logout()` |
| `/api/auth/verify` | GET | api.js | `authAPI.verify()` |
| `/api/auth/register` | POST | api.js | `authAPI.register()` |

### Employee Endpoints

| Endpoint | Method | Frontend File | Function |
|----------|--------|---------------|----------|
| `/api/employees` | GET | employee.js | `employeeAPI.getAll()` |
| `/api/employees/:id` | GET | employee.js | `employeeAPI.getById()` |
| `/api/employees` | POST | employee.js | `employeeAPI.create()` |
| `/api/employees/:id` | PUT | employee.js | `employeeAPI.update()` |
| `/api/employees/:id` | DELETE | employee.js | `employeeAPI.delete()` |
| `/api/employees/stats` | GET | dashboard.js | `employeeAPI.getStats()` |

---

## Request/Response Flow Examples

### Example 1: User Login

**1. Frontend Request** (auth.js):
```javascript
const response = await fetch('http://localhost:5000/api/auth/login', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ username: 'admin', password: 'admin123' })
});
```

**2. Backend Processing** (auth_controller.py):
```python
# Verify credentials
user = self.user_model.find_by_username(username)
if bcrypt.checkpw(password.encode('utf-8'), user['password_hash'].encode('utf-8')):
    token = jwt.encode(...)
    return {'token': token, 'user': {...}}
```

**3. Frontend Response** (auth.js):
```javascript
const data = await response.json();
// { "token": "eyJ0eXAi...", "user": { "id": 1, "username": "admin" } }
localStorage.setItem('ems_token', data.token);
localStorage.setItem('ems_user', JSON.stringify(data.user));
```

---

### Example 2: Fetch Employee List

**1. Frontend Request** (employee.js):
```javascript
const response = await fetch('http://localhost:5000/api/employees', {
    method: 'GET',
    headers: {
        'Content-Type': 'application/json',
        'Authorization': `Bearer ${localStorage.getItem('ems_token')}`
    }
});
```

**2. Backend Processing** (employee_routes.py → employee_controller.py → employee_model.py):
```python
# 1. Verify JWT token (middleware)
@token_required
def get_employees(current_user):
    # 2. Get employees from database
    employees = employee_controller.get_all(department, role, search)
    # 3. Return JSON
    return jsonify(employees), 200
```

**3. Frontend Response** (employee.js):
```javascript
const data = await response.json();
// { "count": 156, "employees": [ {...}, {...}, ... ] }
displayEmployees(data.employees);
```

---

### Example 3: Create New Employee

**1. Frontend Request** (employee.js):
```javascript
const response = await fetch('http://localhost:5000/api/employees', {
    method: 'POST',
    headers: {
        'Content-Type': 'application/json',
        'Authorization': `Bearer ${token}`
    },
    body: JSON.stringify({
        name: "John Doe",
        email: "john@example.com",
        department: "Engineering",
        role: "Developer",
        hire_date: "2024-01-15",
        salary: 75000
    })
});
```

**2. Backend Processing**:
```python
# 1. Validate token (auth_middleware.py)
# 2. Validate employee data (validation_middleware.py)
# 3. Create employee (employee_controller.py)
employee_id = self.employee_model.create(name, email, department, ...)
# 4. Return created employee
return employee_model.find_by_id(employee_id)
```

**3. Frontend Response**:
```javascript
const employee = await response.json();
// { "id": 157, "name": "John Doe", ... }
closeModal();
refreshEmployeeList();
```

---

## Data Flow Diagrams

### Authentication Data Flow

```
┌──────────────┐
│ login.html   │
│              │
│ [Username]   │
│ [Password]   │
│ [Login Btn]  │
└──────┬───────┘
       │ Submit Form
       ↓
┌──────────────────────────────────────┐
│ auth.js                              │
│ authAPI.login(credentials)           │
└──────┬───────────────────────────────┘
       │ POST /api/auth/login
       │ { username, password }
       ↓
┌──────────────────────────────────────┐
│ Backend: auth_routes.py              │
│ @auth_bp.route('/login')             │
└──────┬───────────────────────────────┘
       │
       ↓
┌──────────────────────────────────────┐
│ Backend: auth_controller.py          │
│ AuthController.login()               │
│ - Find user in database              │
│ - Verify password (bcrypt)           │
│ - Generate JWT token                 │
└──────┬───────────────────────────────┘
       │ Return: { token, user }
       ↓
┌──────────────────────────────────────┐
│ Frontend: auth.js                    │
│ - Store token in localStorage        │
│ - Store user in localStorage         │
│ - Redirect to dashboard.html         │
└──────────────────────────────────────┘
```

### Employee CRUD Data Flow

```
┌──────────────┐
│ index.html   │
│              │
│ [+ Add Emp]  │ ──────► Open Modal
│              │
│ [Employee    │
│  Table]      │
└──────────────┘
       │
       ↓ Click Edit/Delete
┌──────────────────────────────────────┐
│ employee.js                          │
│ - editEmployee(id)                   │
│ - deleteEmployee(id)                 │
│ - createEmployee(data)               │
└──────┬───────────────────────────────┘
       │ API Request with JWT
       ↓
┌──────────────────────────────────────┐
│ Backend: employee_routes.py          │
│ @token_required                      │
│ @validate_employee                   │
└──────┬───────────────────────────────┘
       │
       ↓
┌──────────────────────────────────────┐
│ Backend: employee_controller.py      │
│ - create() / update() / delete()     │
└──────┬───────────────────────────────┘
       │
       ↓
┌──────────────────────────────────────┐
│ Backend: employee_model.py           │
│ - SQL queries to Oracle DB           │
└──────┬───────────────────────────────┘
       │ Return data
       ↓
┌──────────────────────────────────────┐
│ Frontend: employee.js                │
│ - Update UI                          │
│ - Refresh employee list              │
│ - Close modal                        │
└──────────────────────────────────────┘
```

---

## Security Integration

### JWT Token Management

**Storage** (Frontend):
```javascript
// Store token after login
localStorage.setItem('ems_token', token);

// Retrieve for API requests
const token = localStorage.getItem('ems_token');

// Clear on logout
localStorage.removeItem('ems_token');
```

**Verification** (Backend):
```python
# auth_middleware.py
def token_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        token = request.headers.get('Authorization').split(' ')[1]
        data = jwt.decode(token, jwt_secret, algorithms=['HS256'])
        current_user = {'id': data['user_id'], 'username': data['username']}
        return f(current_user, *args, **kwargs)
    return decorated
```

### Protected Routes

All employee endpoints require authentication:

```javascript
// Frontend: api.js
async function apiRequest(endpoint, options = {}) {
    const token = getToken();
    const headers = {
        'Content-Type': 'application/json',
        ...options.headers
    };
    
    if (token) {
        headers['Authorization'] = `Bearer ${token}`;
    }
    
    return fetch(`${API_BASE_URL}${endpoint}`, { ...options, headers });
}
```

```python
# Backend: employee_routes.py
@employee_bp.route('', methods=['GET'])
@token_required  # ← Decorator ensures authentication
def get_employees(current_user):
    employees = employee_controller.get_all()
    return jsonify(employees), 200
```

---

## Error Handling Integration

### Frontend Error Handling

```javascript
// api.js
async function apiRequest(endpoint, options = {}) {
    try {
        const response = await fetch(url, config);
        const data = await response.json();
        
        if (!response.ok) {
            throw new Error(data.error || 'An error occurred');
        }
        
        return data;
    } catch (error) {
        console.error('API Error:', error);
        throw error;  // Re-throw to be handled by calling function
    }
}
```

### Backend Error Handling

```python
# employee_routes.py
@employee_bp.route('', methods=['POST'])
@token_required
@validate_employee
def create_employee(current_user):
    try:
        data = request.get_json()
        employee = employee_controller.create(data)
        return jsonify(employee), 201
    except ValueError as e:
        return jsonify({'error': str(e)}), 400
    except Exception as e:
        return jsonify({'error': 'Internal server error'}), 500
```

---

## Testing the Integration

### 1. Backend Health Check

```bash
curl http://localhost:5000/api/health
```

Expected response:
```json
{
  "status": "healthy",
  "message": "Employee Management System API is running"
}
```

### 2. Test Authentication

```bash
curl -X POST http://localhost:5000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{"username": "admin", "password": "admin123"}'
```

Expected response:
```json
{
  "message": "Login successful",
  "token": "eyJ0eXAiOi...",
  "user": {
    "id": 1,
    "username": "admin"
  }
}
```

### 3. Test Employee API (with token)

```bash
curl http://localhost:5000/api/employees \
  -H "Authorization: Bearer YOUR_TOKEN_HERE"
```

Expected response:
```json
{
  "count": 0,
  "employees": []
}
```

---

## Integration Checklist

### Backend Setup
- [x] Flask app configured with CORS
- [x] Environment variables loaded (.env)
- [x] Database connection established
- [x] Routes registered (auth, employees)
- [x] JWT secret configured
- [x] Error handling implemented

### Frontend Setup
- [x] API base URL configured
- [x] Token storage (localStorage)
- [x] Authentication flow implemented
- [x] Protected routes with token
- [x] Error handling and display
- [x] Form validation

### Security
- [x] Password hashing (bcrypt)
- [x] JWT token authentication
- [x] CORS configured
- [x] Input validation (frontend & backend)
- [x] SQL injection protection (parameterized queries)
- [x] XSS prevention (HTML escaping)

---

## Troubleshooting Integration Issues

### Issue: CORS Error

**Symptoms:**
```
Access to fetch at 'http://localhost:5000/api/auth/login' from origin 
'http://localhost:8000' has been blocked by CORS policy
```

**Solution:**
1. Check CORS is enabled in [backend/app.py](backend/app.py)
2. Verify Flask-CORS is installed: `pip install Flask-CORS`
3. Restart backend server

### Issue: 401 Unauthorized

**Symptoms:**
```
{"error": "Token is missing"}
```

**Solution:**
1. Check token is stored in localStorage
2. Verify Authorization header format: `Bearer <token>`
3. Check token hasn't expired (24 hours by default)

### Issue: 500 Internal Server Error

**Symptoms:**
Backend returns 500 error for valid requests

**Solution:**
1. Check backend console for error messages
2. Verify database connection in `.env`
3. Check Oracle database is running
4. Verify all required Python packages are installed

### Issue: Frontend can't connect to backend

**Symptoms:**
```
Failed to fetch
```

**Solution:**
1. Verify backend is running: `python backend/app.py`
2. Check backend URL in [frontend/js/api.js](frontend/js/api.js)
3. Test health endpoint: `curl http://localhost:5000/api/health`

---

## File Structure Reference

```
├── frontend/
│   ├── login.html            ─┐
│   ├── dashboard.html         │  HTML Pages
│   ├── index.html            ─┘
│   ├── css/
│   │   └── styles.css        ─── Styling
│   └── js/
│       ├── api.js            ─── API Communication Layer
│       ├── auth.js           ─── Login Logic
│       ├── dashboard.js      ─── Dashboard Logic
│       └── employee.js       ─── Employee Management
│
├── backend/
│   ├── app.py                ─── Flask Application Entry
│   ├── config/
│   │   └── database.py       ─── Oracle DB Connection
│   ├── routes/
│   │   ├── auth_routes.py    ─┐
│   │   └── employee_routes.py─┘  API Endpoints
│   ├── controllers/
│   │   ├── auth_controller.py     ─┐
│   │   └── employee_controller.py ─┘  Business Logic
│   ├── models/
│   │   ├── user_model.py     ─┐
│   │   └── employee_model.py ─┘  Database Models
│   ├── middleware/
│   │   ├── auth_middleware.py     ─── JWT Verification
│   │   └── validation_middleware.py ─── Input Validation
│   └── utils/
│       └── validators.py     ─── Validation Functions
```

---

## API Request Examples in JavaScript

### Login
```javascript
const response = await fetch('http://localhost:5000/api/auth/login', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ username: 'admin', password: 'admin123' })
});
```

### Get All Employees
```javascript
const response = await fetch('http://localhost:5000/api/employees', {
    method: 'GET',
    headers: {
        'Content-Type': 'application/json',
        'Authorization': `Bearer ${token}`
    }
});
```

### Create Employee
```javascript
const response = await fetch('http://localhost:5000/api/employees', {
    method: 'POST',
    headers: {
        'Content-Type': 'application/json',
        'Authorization': `Bearer ${token}`
    },
    body: JSON.stringify({
        name: "John Doe",
        email: "john@example.com",
        department: "Engineering",
        role: "Developer",
        hire_date: "2024-01-15",
        salary: 75000
    })
});
```

### Update Employee
```javascript
const response = await fetch(`http://localhost:5000/api/employees/1`, {
    method: 'PUT',
    headers: {
        'Content-Type': 'application/json',
        'Authorization': `Bearer ${token}`
    },
    body: JSON.stringify({
        name: "John Doe Updated",
        salary: 85000
    })
});
```

### Delete Employee
```javascript
const response = await fetch(`http://localhost:5000/api/employees/1`, {
    method: 'DELETE',
    headers: {
        'Authorization': `Bearer ${token}`
    }
});
```

---

**Frontend-Backend Integration Complete ✅**

The application is fully integrated and ready to use. Both frontend and backend communicate seamlessly through RESTful API endpoints with JWT authentication.
