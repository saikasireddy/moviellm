# Check Proxy Status

## 🔍 How to Check if Proxy is Running

### Method 1: Check the Terminal

Look at **Terminal 2** where you started the proxy. You should see:

```
🚀 Starting Ollama proxy on http://localhost:5000
📝 Configure Cursor Base URL: http://localhost:5000/v1
🛑 Press Ctrl+C to stop
 * Running on http://127.0.0.1:5000
```

If you see this, the proxy is **running** ✅

### Method 2: Test the Health Endpoint

In a new terminal, run:

```bash
curl http://localhost:5000/health
```

You should see:
```json
{"status":"ok","proxy":"running"}
```

If you get this, the proxy is **running** ✅

### Method 3: Check Port 5000

```bash
lsof -i :5000
```

If you see a Python process, the proxy is **running** ✅

## 🚀 If Proxy is NOT Running

### Start the Proxy

**Option 1: Use the script**
```bash
cd /Users/sai/Documents/Finetuning
./start_proxy.sh
```

**Option 2: Manual start**
```bash
cd /Users/sai/Documents/Finetuning
source venv/bin/activate
python3 ollama_proxy.py
```

## ❌ Common Errors

### "Address already in use" (Port 5000)

Something else is using port 5000. Fix it:

```bash
# Find what's using port 5000
lsof -i :5000

# Kill it (replace PID with the actual number)
kill -9 PID

# Or use a different port - edit ollama_proxy.py:
# Change: app.run(port=5000) to app.run(port=5001)
# Then use http://localhost:5001/v1 in Cursor
```

### "ModuleNotFoundError: No module named 'flask'"

Install dependencies:

```bash
source venv/bin/activate
pip install flask requests
```

### Proxy starts but Cursor still has errors

1. Make sure Ollama is running (Terminal 1)
2. Verify Cursor Base URL: `http://localhost:5000/v1`
3. Try restarting the proxy
4. Check the proxy terminal for error messages

## ✅ Quick Status Check

Run this to check everything:

```bash
# Check Ollama (Terminal 1 should show this)
curl http://localhost:11434/api/tags

# Check Proxy (Terminal 2 should be running)
curl http://localhost:5000/health

# If both work, you're good to go!
```

## 📝 Next Steps

1. **If proxy is running**: Update Cursor Base URL to `http://localhost:5000/v1`
2. **If proxy is NOT running**: Start it using the commands above
3. **If you see errors**: Check the error messages and fix them

---

**Current Status**: Check Terminal 2 to see if the proxy is running!
