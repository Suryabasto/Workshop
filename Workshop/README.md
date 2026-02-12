# Employee Management System

A full-stack web application for managing employee records with CRUD operations, search/filter capabilities, authentication, and dashboard analytics.

## 🎨 UI Mockup & Design

> **📋 [Complete UI Documentation Index](UI-INDEX.md)** - Start here for all design resources

### Design Documentation
- **[Interactive UI Mockup](UI-MOCKUP.html)** - Full visual mockups with color palette, typography, and all screens
- **[Design Guide](UI-DESIGN-GUIDE.md)** - Complete design system, components, accessibility guidelines  
- **[Wireframes](WIREFRAMES.md)** - ASCII wireframes and quick reference for all screens

The design includes:
- Color palette and typography specifications
- All screen mockups (Login, Dashboard, Employee List, Modals)
- Responsive design layouts for desktop, tablet, and mobile
- Component library with reusable UI elements
- User flow diagrams and accessibility features

## Features

- ✅ Complete CRUD operations for employee management
- 🔐 JWT-based authentication with login/logout
- 📊 Dashboard with employee statistics and analytics
- 🔍 Search and filter employees by department and role
- 📱 Responsive UI that works on desktop and mobile
- 🎨 Modern, clean user interface
- ⚡ RESTful API design
- ✔️ Input validation and error handling

## Technology Stack

### Backend
- **Framework**: Python Flask 3.0
- **Database**: Oracle SQL Developer
- **Authentication**: JWT (JSON Web Tokens)
- **Password Hashing**: bcrypt
- **CORS**: Flask-CORS

### Frontend
- **HTML5** - Structure
- **CSS3** - Styling (responsive design)
- **Vanilla JavaScript** - Interactivity
- **Fetch API** - HTTP requests

## Project Structure

```
employee-management-system/
├── backend/
│   ├── app.py                      # Flask application entry point
│   ├── requirements.txt            # Python dependencies
│   ├── config/
│   │   ├── __init__.py
│   │   └── database.py            # Oracle database configuration
│   ├── routes/
│   │   ├── __init__.py
│   │   ├── auth_routes.py         # Authentication endpoints
│   │   └── employee_routes.py     # Employee CRUD endpoints
│   ├── controllers/
│   │   ├── __init__.py
│   │   ├── auth_controller.py     # Authentication logic
│   │   └── employee_controller.py # Employee business logic
│   ├── models/
│   │   ├── __init__.py
│   │   ├── user_model.py          # User database model
│   │   └── employee_model.py      # Employee database model
│   ├── middleware/
│   │   ├── __init__.py
│   │   ├── auth_middleware.py     # JWT validation middleware
│   │   └── validation_middleware.py # Input validation
│   └── utils/
│       ├── __init__.py
│       └── validators.py          # Validation utilities
├── frontend/
│   ├── index.html                 # Employee list page
│   ├── login.html                 # Login page
│   ├── dashboard.html             # Dashboard page
│   ├── css/
│   │   └── styles.css             # Application styles
│   └── js/
│       ├── api.js                 # API communication layer
│       ├── auth.js                # Authentication logic
│       ├── dashboard.js           # Dashboard functionality
│       └── employee.js            # Employee management
├── .env.example                   # Environment variables template
├── .gitignore                     # Git ignore rules
└── README.md                      # This file
```

## Prerequisites

- Python 3.8 or higher
- Oracle Database (Oracle SQL Developer)
- pip (Python package manager)
- Modern web browser (Chrome, Firefox, Safari, Edge)

## Installation & Setup

### 1. Clone the Repository

```bash
git clone <repository-url>
cd employee-management-system
```

### 2. Configure Oracle Database

Make sure Oracle Database is installed and running. Note your connection details:
- Username
- Password
- DSN (Data Source Name) - typically `localhost:1521/XEPDB1`

### 3. Configure Environment Variables

Copy the example environment file and update with your settings:

```bash
cp .env.example .env
```

Edit `.env` file with your Oracle database credentials:

```env
# Flask Configuration
FLASK_APP=backend/app.py
FLASK_ENV=development
SECRET_KEY=your-secret-key-here

# Oracle Database Configuration
ORACLE_USER=your_oracle_username
ORACLE_PASSWORD=your_oracle_password
ORACLE_DSN=localhost:1521/XEPDB1
ORACLE_ENCODING=UTF-8

# JWT Configuration
JWT_SECRET_KEY=your-jwt-secret-key-here
JWT_EXPIRATION_HOURS=24

# Server Configuration
PORT=5000
HOST=0.0.0.0
```

### 4. Install Python Dependencies

```bash
cd backend
pip install -r requirements.txt
```

### 5. Initialize Database

Create the database tables by running:

```bash
python config/database.py
```

This will create the following tables:
- `USERS` - For authentication
- `EMPLOYEES` - For employee records

### 6. Create Initial Admin User

Start the Flask application:

```bash
python app.py
```

Then make a POST request to create the first admin user:

```bash
curl -X POST http://localhost:5000/api/auth/register \
  -H "Content-Type: application/json" \
  -d '{"username": "admin", "password": "admin123"}'
```

Or use the frontend after starting the server (see step 7).

### 7. Start the Application

#### 🚀 Quick Start (Recommended)

**Windows:**
```bash
start-all.bat
```

**Mac/Linux:**
```bash
chmod +x start-all.sh
./start-all.sh
```

This will automatically:
- Start the backend server (Port 5000)
- Start the frontend server (Port 8000)
- Open your browser to the login page

#### Manual Start (Alternative)

**Backend (Terminal 1):**
```bash
cd backend
python app.py
```

The API will be available at: `http://localhost:5000`

**Frontend (Terminal 2):**

For the frontend, you can use any static file server. Here are a few options:

**Option A: Python HTTP Server**
```bash
cd frontend
python -m http.server 8000
```

**Option B: Node.js http-server** (if you have Node.js installed)
```bash
cd frontend
npx http-server -p 8000
```

**Option C: VS Code Live Server Extension**
- Install the "Live Server" extension in VS Code
- Right-click on `frontend/login.html` and select "Open with Live Server"

The frontend will be available at: `http://localhost:8000`

#### 🌐 Access Points

Once both servers are running:
- **Application Home**: http://localhost:8000 or open [index.html](index.html)
- **Login Page**: http://localhost:8000/login.html
- **Backend API**: http://localhost:5000/api
- **API Health Check**: http://localhost:5000/api/health

## Usage

### 1. Login

1. Navigate to `http://localhost:8000/login.html`
2. Enter your credentials:
   - Username: `admin`
   - Password: `admin123`
3. Click "Login"

### 2. Dashboard

After login, you'll see the dashboard showing:
- Total employees
- Average salary
- Recent hires (last 30 days)
- Number of departments
- Employee distribution by department
- Employee distribution by role

### 3. Employee Management

Click on "Employees" tab to:
- **View all employees** in a table
- **Search** employees by name or email
- **Filter** by department or role
- **Add new employee** using the "+ Add Employee" button
- **Edit employee** by clicking the "Edit" button
- **Delete employee** by clicking the "Delete" button

## API Documentation

### Authentication Endpoints

#### Register User
```
POST /api/auth/register
Content-Type: application/json

{
  "username": "admin",
  "password": "admin123"
}
```

#### Login
```
POST /api/auth/login
Content-Type: application/json

{
  "username": "admin",
  "password": "admin123"
}
```

#### Logout
```
POST /api/auth/logout
Authorization: Bearer <token>
```

#### Verify Token
```
GET /api/auth/verify
Authorization: Bearer <token>
```

### Employee Endpoints

All employee endpoints require authentication (Bearer token in Authorization header).

#### Get All Employees
```
GET /api/employees
GET /api/employees?department=Engineering
GET /api/employees?role=Developer
GET /api/employees?search=john
```

#### Get Employee by ID
```
GET /api/employees/{id}
```

#### Create Employee
```
POST /api/employees
Content-Type: application/json

{
  "name": "John Doe",
  "email": "john@example.com",
  "department": "Engineering",
  "role": "Software Engineer",
  "hire_date": "2024-01-15",
  "salary": 75000
}
```

#### Update Employee
```
PUT /api/employees/{id}
Content-Type: application/json

{
  "name": "John Doe",
  "email": "john@example.com",
  "department": "Engineering",
  "role": "Senior Software Engineer",
  "hire_date": "2024-01-15",
  "salary": 85000
}
```

#### Delete Employee
```
DELETE /api/employees/{id}
```

#### Get Statistics
```
GET /api/employees/stats
```

## Database Schema

### USERS Table
```sql
CREATE TABLE USERS (
    id NUMBER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    username VARCHAR2(100) UNIQUE NOT NULL,
    password_hash VARCHAR2(255) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
```

### EMPLOYEES Table
```sql
CREATE TABLE EMPLOYEES (
    id NUMBER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    name VARCHAR2(200) NOT NULL,
    email VARCHAR2(200) UNIQUE NOT NULL,
    department VARCHAR2(100) NOT NULL,
    role VARCHAR2(100) NOT NULL,
    hire_date DATE NOT NULL,
    salary NUMBER(10, 2) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
```

## Security Features

- **Password Hashing**: Passwords are hashed using bcrypt
- **JWT Authentication**: Stateless authentication with expiring tokens
- **Input Validation**: Both client-side and server-side validation
- **SQL Injection Protection**: Parameterized queries
- **XSS Prevention**: HTML escaping in frontend
- **CORS Configuration**: Controlled cross-origin access

## Troubleshooting

### Database Connection Issues

If you encounter database connection errors:

1. Verify Oracle Database is running
2. Check your credentials in `.env` file
3. Ensure the DSN format is correct (e.g., `localhost:1521/XEPDB1`)
4. Test connection using SQL Developer or SQL*Plus

### Module Import Errors

If you see "ModuleNotFoundError":

```bash
# Make sure you're in the backend directory
cd backend

# Reinstall dependencies
pip install -r requirements.txt
```

### CORS Errors

If you see CORS errors in the browser console:

1. Make sure Flask-CORS is installed: `pip install Flask-CORS`
2. Verify the Flask app is running on port 5000
3. Check that the frontend is making requests to `http://localhost:5000`

## License

This project is licensed under the MIT License.

## Author

Created for the Employee Management System workshop.

## UI/UX Design Documentation

### Design System
- **Primary Color**: #2563eb (Blue)
- **Secondary Color**: #64748b (Slate)
- **Success**: #10b981 (Green)
- **Danger**: #ef4444 (Red)
- **Warning**: #f59e0b (Amber)

### Screens
1. **Login Page** - Gradient background with centered authentication card
2. **Dashboard** - Statistics overview with charts and analytics
3. **Employee List** - Table view with search, filter, and CRUD operations
4. **Employee Modal** - Add/Edit employee form in modal overlay

### Responsive Breakpoints
- **Desktop**: > 1200px (4-column stats grid)
- **Tablet**: 768px - 1200px (2-column stats grid)
- **Mobile**: < 768px (Single column, stacked layout)

For complete UI specifications, open [UI-MOCKUP.html](UI-MOCKUP.html) in your browser.

## Frontend-Backend Integration

The application features complete integration between frontend and backend:

- **RESTful API Communication**: All data exchange via JSON endpoints
- **JWT Authentication**: Secure token-based auth with localStorage
- **CORS Enabled**: Cross-origin requests between frontend (8000) and backend (5000)
- **Error Handling**: Comprehensive error handling on both layers
- **Real-time Updates**: Immediate UI refresh after CRUD operations

See [INTEGRATION.md](INTEGRATION.md) for detailed integration documentation.

## Support

For issues and questions, please create an issue in the repository.
