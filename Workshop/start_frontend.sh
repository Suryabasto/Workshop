#!/bin/bash
echo "Starting Employee Management System Frontend..."
cd frontend
echo ""
echo "Frontend server starting at http://localhost:8000"
echo ""
echo "Available pages:"
echo "- Login: http://localhost:8000/login.html"
echo "- Dashboard: http://localhost:8000/dashboard.html"
echo "- Employees: http://localhost:8000/index.html"
echo ""
python -m http.server 8000
