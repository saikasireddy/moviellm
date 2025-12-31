#!/bin/bash
# Script to verify Ollama and proxy are running correctly for Cursor integration

echo "🔍 Checking MovieLLM setup for Cursor..."
echo ""

# Colors for output
GREEN='\033[0;32m'
RED='\033[0;31m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Track if everything is OK
ALL_OK=true

# Check 1: Ollama running on port 11434
echo -n "1. Checking if Ollama is running (port 11434)... "
if lsof -i :11434 >/dev/null 2>&1; then
    echo -e "${GREEN}✅ Running${NC}"
else
    echo -e "${RED}❌ NOT running${NC}"
    echo "   → Start with: ./start_ollama.sh"
    ALL_OK=false
fi

# Check 2: Proxy running on port 5001
echo -n "2. Checking if proxy is running (port 5001)... "
if lsof -i :5001 >/dev/null 2>&1; then
    echo -e "${GREEN}✅ Running${NC}"

    # Check 3: Proxy health endpoint
    echo -n "3. Testing proxy health endpoint... "
    HEALTH=$(curl -s http://localhost:5001/health 2>/dev/null)
    if echo "$HEALTH" | grep -q "ok"; then
        echo -e "${GREEN}✅ Healthy${NC}"
    else
        echo -e "${RED}❌ Unhealthy${NC}"
        echo "   Response: $HEALTH"
        ALL_OK=false
    fi
else
    echo -e "${RED}❌ NOT running${NC}"
    echo "   → Start with: ./start_proxy.sh"
    echo -n "3. Testing proxy health endpoint... "
    echo -e "${YELLOW}⊘ Skipped (proxy not running)${NC}"
    ALL_OK=false
fi

# Check 4: MovieLLM model exists in Ollama
echo -n "4. Checking if moviellm model exists... "
if ollama list 2>/dev/null | grep -q "moviellm"; then
    echo -e "${GREEN}✅ Available${NC}"
else
    echo -e "${RED}❌ NOT found${NC}"
    echo "   → Create with: ollama create moviellm -f Modelfile"
    ALL_OK=false
fi

echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"

if [ "$ALL_OK" = true ]; then
    echo -e "${GREEN}✅ All checks passed! Ready to use in Cursor${NC}"
    echo ""
    echo "📝 Cursor Configuration:"
    echo "   1. Open Cursor Settings (Cmd + Shift + J)"
    echo "   2. Go to Models section"
    echo "   3. Add/edit moviellm:"
    echo "      • Model name: moviellm"
    echo "      • Override OpenAI Base URL: ON"
    echo "      • Base URL: http://localhost:5001/v1"
    echo "      • API Key: ollama"
    echo ""
    echo "🧪 Test in Cursor Chat (Cmd + L):"
    echo "   Genre: Horror. Keywords: haunted typewriter, blood ink, failed writer."
else
    echo -e "${RED}❌ Some checks failed. Fix the issues above and try again.${NC}"
    echo ""
    echo "Quick start guide:"
    echo "  Terminal 1: ./start_ollama.sh"
    echo "  Terminal 2: ./start_proxy.sh"
fi

echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
