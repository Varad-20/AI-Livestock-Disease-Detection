#!/bin/bash
# ========================================
# Livestock Disease Detection - Startup
# ========================================

clear
echo ""
echo "============================================================"
echo "  AI-Based Early Disease Detection in Livestock"
echo "  Hackathon-Ready Demo Application"
echo "============================================================"
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "[ERROR] Python 3 is not installed"
    echo "Please install Python 3.8+ from https://www.python.org"
    exit 1
fi

echo "[✓] Python found"
python3 --version

# Check if requirements are installed
echo "[*] Checking dependencies..."
if ! python3 -c "import flask" 2>/dev/null; then
    echo "[!] Installing required packages..."
    pip install -r requirements.txt
else
    echo "[✓] All dependencies installed"
fi

# Create directories
mkdir -p models data templates static
echo "[✓] Project directories ready"

# Start the application
echo ""
echo "[*] Starting application..."
echo ""
python3 app.py
