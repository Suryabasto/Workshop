#!/bin/bash

echo "═══════════════════════════════════════════════════════════"
echo " Employee Management System - Complete Startup"
echo "═══════════════════════════════════════════════════════════"
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "[ERROR] Python 3 is not installed"
    echo "Please install Python 3.8+ from https://www.python.org/"
    exit 1
fi

echo "[✓] Python detected: $(python3 --version)"
echo ""

# Start Backend
echo "───────────────────────────────────────────────────────────"
echo " Step 1: Starting Backend Server (Port 5000)"
echo "───────────────────────────────────────────────────────────"
echo ""

osascript -e 'tell app "Terminal" to do script "cd \"'$(pwd)'/backend\" && python3 app.py"' 2>/dev/null || \
gnome-terminal -- bash -c "cd backend && python3 app.py; exec bash" 2>/dev/null || \
xterm -e "cd backend && python3 app.py" 2>/dev/null || \
(cd backend && python3 app.py &)

sleep 3

echo "[✓] Backend server starting..."
echo "    URL: http://localhost:5000"
echo ""

# Start Frontend
echo "───────────────────────────────────────────────────────────"
echo " Step 2: Starting Frontend Server (Port 8000)"
echo "───────────────────────────────────────────────────────────"
echo ""

osascript -e 'tell app "Terminal" to do script "cd \"'$(pwd)'/frontend\" && python3 -m http.server 8000"' 2>/dev/null || \
gnome-terminal -- bash -c "cd frontend && python3 -m http.server 8000; exec bash" 2>/dev/null || \
xterm -e "cd frontend && python3 -m http.server 8000" 2>/dev/null || \
(cd frontend && python3 -m http.server 8000 &)

sleep 3

echo "[✓] Frontend server starting..."
echo "    URL: http://localhost:8000"
echo ""

# Wait for servers to start
echo "Waiting for servers to initialize..."
sleep 5

echo ""
echo "═══════════════════════════════════════════════════════════"
echo " ✓ Employee Management System Started Successfully!"
echo "═══════════════════════════════════════════════════════════"
echo ""
echo " Backend API:  http://localhost:5000"
echo " Frontend App: http://localhost:8000"
echo " Login Page:   http://localhost:8000/login.html"
echo ""
echo " Default Credentials:"
echo " Username: admin"
echo " Password: admin123"
echo ""
echo "───────────────────────────────────────────────────────────"
echo " Quick Links:"
echo "───────────────────────────────────────────────────────────"
echo " • Dashboard:  http://localhost:8000/dashboard.html"
echo " • Employees:  http://localhost:8000/index.html"
echo " • UI Mockup:  http://localhost:8000/../UI-MOCKUP.html"
echo ""
echo " Press Ctrl+C in the server terminals to stop the servers"
echo "═══════════════════════════════════════════════════════════"
echo ""

# Open browser (Mac, Linux)
sleep 2
if command -v open &> /dev/null; then
    open http://localhost:8000/login.html
elif command -v xdg-open &> /dev/null; then
    xdg-open http://localhost:8000/login.html
fi

echo "Servers are running. Check the terminal windows for logs."
echo ""
