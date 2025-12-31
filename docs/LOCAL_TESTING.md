# Testing MovieLLM Locally

You can test MovieLLM on localhost without using Cursor. This is useful for:
- Verifying the model works
- Quick testing without ngrok
- Debugging issues
- Experimenting with prompts

## Method 1: Ollama CLI (Simplest)

**Direct interaction with the model:**

```bash
ollama run moviellm
```

Then type your prompts interactively:
```
Genre: Horror. Keywords: haunted typewriter, blood ink, failed writer.
```

**One-line test:**
```bash
echo "Genre: Sci-Fi Noir. Keywords: rainy city, robot heart, detective." | ollama run moviellm
```

**Pros:**
- Simplest method
- No proxy needed
- Direct model access

**Cons:**
- Interactive mode only
- No API format
- Can't test the full Cursor stack

## Method 2: Python Test Script (Recommended)

**Run the test script:**
```bash
python3 test_moviellm_local.py
```

This will:
1. Check if Ollama and proxy are running
2. Test the full stack (proxy + Ollama)
3. Generate a horror movie plot
4. Verify everything works

**Custom prompt:**
```bash
python3 test_moviellm_local.py "Genre: Romance. Keywords: coffee shop, rain, second chance."
```

**Pros:**
- Tests full Cursor stack
- Checks service health
- Easy to use
- Supports custom prompts

**Cons:**
- Requires Python
- Requires services running

## Method 3: curl to Proxy (Advanced)

**Test the proxy endpoint:**

```bash
curl -X POST http://localhost:5001/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "moviellm",
    "messages": [
      {"role": "user", "content": "Genre: Action. Keywords: ticking bomb, skyscraper, elevator."}
    ],
    "stream": false,
    "temperature": 1.5
  }' | python3 -m json.tool
```

**Pros:**
- Tests exact API format
- Shows raw JSON response
- Good for debugging

**Cons:**
- Verbose command
- Requires jq or python for formatting
- Manual JSON construction

## Method 4: curl to Ollama Direct

**Bypass the proxy and test Ollama directly:**

```bash
curl -X POST http://localhost:11434/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "moviellm",
    "messages": [
      {"role": "user", "content": "Genre: Thriller. Keywords: witness protection, false identity, conspiracy."}
    ],
    "stream": false
  }' | python3 -m json.tool
```

**Pros:**
- Bypasses proxy
- Tests Ollama directly
- Good for isolating issues

**Cons:**
- Doesn't test proxy
- Not the full Cursor path

## Quick Test Commands

### Horror
```bash
python3 test_moviellm_local.py "Genre: Horror. Keywords: haunted typewriter, blood ink, failed writer."
```

### Sci-Fi
```bash
python3 test_moviellm_local.py "Genre: Sci-Fi Noir. Keywords: rainy city, robot heart, detective."
```

### Action
```bash
python3 test_moviellm_local.py "Genre: Action. Keywords: ticking bomb, skyscraper, elevator."
```

### Romance
```bash
python3 test_moviellm_local.py "Genre: Romance. Keywords: coffee shop, rain, second chance."
```

### Thriller
```bash
python3 test_moviellm_local.py "Genre: Thriller. Keywords: witness protection, false identity, conspiracy."
```

## Testing Results

**What worked locally:**

✅ **Ollama CLI**: Generated complete horror plot "The Writer's Requiem"
- Incorporated all keywords (haunted typewriter, blood ink, failed writer)
- Followed horror genre conventions
- Good narrative structure
- Creative and engaging

✅ **Python Script**: Generated "The Writer's Despair"
- Tested full proxy → Ollama stack
- All services verified
- API format working correctly

## Comparison: Local vs Cursor

| Aspect | Local Testing | Cursor IDE |
|--------|---------------|------------|
| **Speed** | Fast | Slower (ngrok overhead) |
| **Setup** | Simple | Requires ngrok |
| **Use Case** | Quick tests | Production use |
| **SSRF** | No issue | Blocked (needs ngrok) |
| **Interface** | Command line | IDE chat |

## Troubleshooting Local Tests

### "Connection refused"

**Check services:**
```bash
./test_cursor_setup.sh
```

**Start missing services:**
```bash
# Terminal 1
./start_ollama.sh

# Terminal 2
./start_proxy.sh
```

### "Model not found"

**Check if moviellm exists:**
```bash
ollama list
```

**Create if missing:**
```bash
ollama create moviellm -f Modelfile
```

### Python script fails

**Install requests if needed:**
```bash
pip3 install requests
```

## When to Use Each Method

### Use Ollama CLI when:
- Quick interactive testing
- Experimenting with prompts
- Don't need API format
- Want simplest method

### Use Python script when:
- Testing full stack
- Verifying services
- Automated testing
- Need repeatable tests

### Use curl when:
- Debugging API issues
- Testing specific JSON payloads
- Need to see raw responses
- Advanced troubleshooting

### Use Cursor when:
- Production use
- IDE integration
- Code generation
- Real workflow

## Sample Output

**Input:**
```
Genre: Horror. Keywords: haunted typewriter, blood ink, failed writer.
```

**Output:**
```
"The Writer's Requiem"

After years of struggling to write his debut novel, James Wellesley
turns to an antique shop to find inspiration... [full plot generated]

The typewriter, it turns out, was once owned by a writer who traded
his soul for success, and now it's demanding the same from James...
```

## Next Steps

1. **Test locally** to verify model works ✓
2. **Configure Cursor** with ngrok URL
3. **Test in Cursor** to verify full integration
4. **Fine-tune** with your 100 movie plots (optional)

The model is working perfectly on localhost! When ready, use it in Cursor via ngrok.
