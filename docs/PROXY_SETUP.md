# Ollama Proxy Setup for Cursor

This proxy script fixes compatibility issues between Cursor IDE and Ollama by removing unsupported parameters.

## 🚀 Quick Setup

### Step 1: Install Dependencies

If you're using the virtual environment:

```bash
source venv/bin/activate
pip install flask requests
```

Or install globally:

```bash
pip3 install flask requests
```

### Step 2: Start the Proxy

```bash
cd /Users/sai/Documents/Finetuning
python3 ollama_proxy.py
```

You should see:
```
🚀 Starting Ollama proxy on http://localhost:5000
📝 Configure Cursor Base URL: http://localhost:5000/v1
🛑 Press Ctrl+C to stop
```

**Keep this terminal open!**

### Step 3: Update Cursor Settings

1. **Open Cursor Settings**: `Cmd + Shift + J`
2. **Go to Models** section
3. **Find/edit `moviellm`**
4. **Update Base URL**:
   - Change from: `https://rocco-enterological-mya.ngrok-free.dev/v1`
   - Change to: `http://localhost:5000/v1`
5. **Keep API Key**: `ollama`
6. **Click Save**

### Step 4: Test

1. Open Cursor Chat: `Cmd + L`
2. Select `moviellm` from dropdown
3. Try:
   ```
   Genre: Horror. Keywords: haunted typewriter, blood ink, failed writer.
   ```

## ✅ What This Fixes

The proxy removes `tools` and `tool_choice` parameters that Cursor sends but Ollama doesn't support. This fixes:
- ❌ "Invalid URL" errors
- ❌ "API Key Streaming" errors  
- ❌ Connection issues
- ❌ Tool calling errors

## 🔄 Running Everything

You need **THREE things running**:

1. **Terminal 1**: Ollama (with CORS)
   ```bash
   export OLLAMA_ORIGINS="*"
   ollama serve
   ```

2. **Terminal 2**: Flask Proxy
   ```bash
   cd /Users/sai/Documents/Finetuning
   source venv/bin/activate  # if using venv
   python3 ollama_proxy.py
   ```

3. **Terminal 3**: (Optional) ngrok - **NOT NEEDED** with proxy!
   - You can stop ngrok now if you want
   - The proxy runs on localhost:5000, so ngrok isn't needed

## 🎯 Benefits of Using the Proxy

✅ **No ngrok needed** - Uses localhost directly  
✅ **Fixes compatibility issues** - Removes unsupported parameters  
✅ **Simpler setup** - Just localhost, no external URLs  
✅ **More reliable** - No URL expiration or changes  

## 🆘 Troubleshooting

**"ModuleNotFoundError: No module named 'flask'"**
```bash
source venv/bin/activate
pip install flask requests
```

**Proxy not starting?**
- Make sure Ollama is running first (Terminal 1)
- Check port 5000 is available: `lsof -i :5000`

**Still getting errors in Cursor?**
- Make sure proxy is running (check Terminal 2)
- Verify Base URL is: `http://localhost:5000/v1`
- Try restarting the proxy

**Want to stop the proxy?**
- Press `Ctrl+C` in Terminal 2

## 📝 Alternative: Keep ngrok (if preferred)

If you want to keep using ngrok instead:
1. Stop the proxy (Terminal 2: Ctrl+C)
2. Keep ngrok running (Terminal 3)
3. Use ngrok URL in Cursor: `https://your-ngrok-url.ngrok-free.app/v1`

But the proxy is recommended as it's simpler and fixes the compatibility issues!

## 🎬 Test Prompt

Once everything is set up, try:

```
Genre: Action. Keywords: ticking bomb, skyscraper, elevator. Write the opening scene.
```

Happy generating! 🎥
