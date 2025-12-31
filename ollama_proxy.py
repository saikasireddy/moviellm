#!/usr/bin/env python3
"""
Flask proxy to bridge Cursor IDE with Ollama.
Fixes compatibility issues by removing unsupported parameters (tools, tool_choice).
"""

from flask import Flask, request, Response
import requests

app = Flask(__name__)

# The address of your local Ollama
OLLAMA_URL = "http://localhost:11434/v1/chat/completions"

@app.route('/v1/chat/completions', methods=['POST'])
def proxy():
    """Proxy requests from Cursor to Ollama, removing unsupported parameters."""
    data = request.json
    
    # THE FIX: Remove the 'tools' and 'tool_choice' that Cursor sends
    # Ollama doesn't support these parameters
    data.pop('tools', None)
    data.pop('tool_choice', None)
    
    # Send the "clean" request to Ollama
    try:
        resp = requests.post(OLLAMA_URL, json=data, stream=True, timeout=300)
        return Response(
            resp.iter_content(chunk_size=1024),
            content_type=resp.headers.get('Content-Type', 'text/event-stream')
        )
    except requests.exceptions.RequestException as e:
        return {"error": str(e)}, 500

@app.route('/v1/models', methods=['GET'])
def models():
    """Proxy models endpoint for compatibility."""
    try:
        resp = requests.get("http://localhost:11434/v1/models", timeout=10)
        return Response(resp.content, content_type=resp.headers.get('Content-Type', 'application/json'))
    except requests.exceptions.RequestException as e:
        return {"error": str(e)}, 500

@app.route('/health', methods=['GET'])
def health():
    """Health check endpoint."""
    return {"status": "ok", "proxy": "running"}

if __name__ == '__main__':
    print("🚀 Starting Ollama proxy on http://localhost:5001")
    print("📝 Configure Cursor Base URL: http://localhost:5001/v1")
    print("🛑 Press Ctrl+C to stop")
    app.run(port=5001, debug=False)
