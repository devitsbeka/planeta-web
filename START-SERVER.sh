#!/bin/bash

# PAM Website - Quick Start Script
# Run this to start the development server

echo "=========================================="
echo "  People and Machines (PAM) Website"
echo "  Starting Development Server..."
echo "=========================================="
echo ""

# Kill any existing servers on port 8003
if lsof -ti:8003 > /dev/null 2>&1; then
    echo "⚠ Stopping existing server on port 8003..."
    lsof -ti:8003 | xargs kill -9
    sleep 2
fi

# Start the server
echo "✓ Starting server on port 8003..."
python3 spa_server.py &
SERVER_PID=$!

# Wait for server to start
sleep 3

# Check if server started successfully
if lsof -ti:8003 > /dev/null 2>&1; then
    echo ""
    echo "=========================================="
    echo "  ✅ SERVER RUNNING SUCCESSFULLY!"
    echo "=========================================="
    echo ""
    echo "  🌐 Visit: http://localhost:8003"
    echo ""
    echo "  📝 To stop the server:"
    echo "     killall python3"
    echo ""
    echo "  📚 Documentation:"
    echo "     PAM-TRANSFORMATION-COMPLETE.md"
    echo ""
    echo "=========================================="
else
    echo ""
    echo "✗ Server failed to start"
    echo "  Check if port 8003 is already in use"
    echo ""
fi
