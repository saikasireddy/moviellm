#!/bin/bash
# Script to start ngrok tunnel for the Ollama proxy

echo "🌐 Starting ngrok tunnel for Ollama proxy (port 5001)"
echo ""

# Check if ngrok is already running
if lsof -i :4040 >/dev/null 2>&1; then
    echo "⚠️  ngrok is already running"
    echo ""
    echo "Getting current tunnel URL..."
    NGROK_URL=$(curl -s http://localhost:4040/api/tunnels 2>/dev/null | python3 -m json.tool 2>/dev/null | grep -A 1 "public_url" | grep "https" | head -1 | awk -F'"' '{print $4}')

    if [ -n "$NGROK_URL" ]; then
        echo "✅ ngrok URL: $NGROK_URL"
        echo ""
        echo "📝 Configure Cursor Base URL: ${NGROK_URL}/v1"
    else
        echo "❌ Could not retrieve ngrok URL"
        echo "   Visit http://localhost:4040 to see the dashboard"
    fi
    exit 0
fi

echo "🚀 Starting ngrok..."
echo "🛑 Press Ctrl+C to stop"
echo ""

# Start ngrok
ngrok http 5001 --host-header="localhost:5001"
