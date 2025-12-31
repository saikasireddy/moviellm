#!/bin/bash
# Script to start Ollama with CORS enabled for Cursor integration

echo "🚀 Starting Ollama with CORS enabled"
echo ""

# Check if Ollama is already running
if lsof -i :11434 >/dev/null 2>&1; then
    echo "⚠️  Ollama is already running on port 11434"
    echo "✅ CORS should be enabled if started with this script previously"
    echo ""
    echo "If you need to restart with CORS:"
    echo "  1. Stop Ollama: brew services stop ollama"
    echo "  2. Run this script again"
    exit 0
fi

echo "📝 Setting OLLAMA_ORIGINS to allow all origins"
export OLLAMA_ORIGINS="*"

echo "🔧 Starting Ollama server..."
echo "🛑 Press Ctrl+C to stop"
echo ""

# Start Ollama
ollama serve
