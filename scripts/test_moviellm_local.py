#!/usr/bin/env python3
"""
Test MovieLLM locally via the proxy.
This bypasses Cursor and tests the full stack on localhost.
"""

import requests
import json
import sys

# Test configurations
PROXY_URL = "http://localhost:5001/v1/chat/completions"
OLLAMA_DIRECT_URL = "http://localhost:11434/v1/chat/completions"

# Test prompts
TEST_PROMPTS = [
    {
        "genre": "Horror",
        "keywords": "haunted typewriter, blood ink, failed writer",
    },
    {
        "genre": "Sci-Fi Noir",
        "keywords": "rainy city, robot heart, detective",
    },
    {
        "genre": "Action",
        "keywords": "ticking bomb, skyscraper, elevator",
    },
]


def test_proxy(prompt_text, verbose=True):
    """Test MovieLLM via the proxy (port 5001)."""

    payload = {
        "model": "moviellm",
        "messages": [
            {"role": "user", "content": prompt_text}
        ],
        "stream": False,
        "temperature": 1.5,
    }

    try:
        if verbose:
            print(f"\n{'='*70}")
            print(f"Testing via PROXY (localhost:5001)")
            print(f"Prompt: {prompt_text}")
            print(f"{'='*70}\n")

        response = requests.post(PROXY_URL, json=payload, timeout=60)
        response.raise_for_status()

        result = response.json()

        if "choices" in result and len(result["choices"]) > 0:
            content = result["choices"][0]["message"]["content"]
            if verbose:
                print(content)
                print(f"\n{'='*70}\n")
            return True, content
        else:
            if verbose:
                print(f"❌ Unexpected response format: {result}")
            return False, None

    except requests.exceptions.RequestException as e:
        if verbose:
            print(f"❌ Error: {e}")
        return False, None


def test_ollama_direct(prompt_text, verbose=True):
    """Test MovieLLM directly via Ollama (port 11434)."""

    payload = {
        "model": "moviellm",
        "messages": [
            {"role": "user", "content": prompt_text}
        ],
        "stream": False,
        "temperature": 1.5,
    }

    try:
        if verbose:
            print(f"\n{'='*70}")
            print(f"Testing via OLLAMA DIRECT (localhost:11434)")
            print(f"Prompt: {prompt_text}")
            print(f"{'='*70}\n")

        response = requests.post(OLLAMA_DIRECT_URL, json=payload, timeout=60)
        response.raise_for_status()

        result = response.json()

        if "choices" in result and len(result["choices"]) > 0:
            content = result["choices"][0]["message"]["content"]
            if verbose:
                print(content)
                print(f"\n{'='*70}\n")
            return True, content
        else:
            if verbose:
                print(f"❌ Unexpected response format: {result}")
            return False, None

    except requests.exceptions.RequestException as e:
        if verbose:
            print(f"❌ Error: {e}")
        return False, None


def check_services():
    """Check if required services are running."""
    print("Checking services...")

    # Check proxy
    try:
        resp = requests.get("http://localhost:5001/health", timeout=5)
        if resp.status_code == 200:
            print("✅ Proxy is running (port 5001)")
        else:
            print(f"⚠️  Proxy returned status {resp.status_code}")
    except:
        print("❌ Proxy is NOT running (port 5001)")
        print("   Start with: ./start_proxy.sh")
        return False

    # Check Ollama
    try:
        resp = requests.get("http://localhost:11434/v1/models", timeout=5)
        if resp.status_code == 200:
            models = resp.json()
            if any("moviellm" in str(m) for m in models.get("data", [])):
                print("✅ Ollama is running with moviellm model (port 11434)")
            else:
                print("⚠️  Ollama is running but moviellm model not found")
                return False
        else:
            print(f"⚠️  Ollama returned status {resp.status_code}")
            return False
    except:
        print("❌ Ollama is NOT running (port 11434)")
        print("   Start with: ./start_ollama.sh")
        return False

    print("")
    return True


def main():
    """Run local tests."""
    print("\n" + "="*70)
    print("MovieLLM Local Testing")
    print("="*70 + "\n")

    # Check services first
    if not check_services():
        print("\n❌ Services not ready. Start them first:")
        print("   Terminal 1: ./start_ollama.sh")
        print("   Terminal 2: ./start_proxy.sh")
        sys.exit(1)

    # Run tests
    print("Running tests...\n")

    # Test 1: Horror via proxy
    prompt = f"Genre: {TEST_PROMPTS[0]['genre']}. Keywords: {TEST_PROMPTS[0]['keywords']}."
    success, _ = test_proxy(prompt, verbose=True)

    if not success:
        print("❌ Proxy test failed!")
        sys.exit(1)

    print("✅ All tests passed!")
    print("\nYou can now use MovieLLM in Cursor with ngrok.")


if __name__ == "__main__":
    # If arguments provided, use them as custom prompt
    if len(sys.argv) > 1:
        custom_prompt = " ".join(sys.argv[1:])
        print("\n" + "="*70)
        print("Custom Prompt Test")
        print("="*70)

        if check_services():
            test_proxy(custom_prompt, verbose=True)
    else:
        main()
