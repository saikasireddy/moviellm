#!/bin/bash
# Quick script to start the Ollama proxy

cd /Users/sai/Documents/Finetuning

# Activate virtual environment if it exists
if [ -d "venv" ]; then
    source venv/bin/activate
fi

echo "🚀 Starting Ollama proxy..."
echo "📝 Configure Cursor Base URL: http://localhost:5001/v1"
echo "🛑 Press Ctrl+C to stop"
echo ""

python3 ollama_proxy.py
