# Quick Start: Ollama Proxy

## ✅ Dependencies Installed!

Flask and requests are now installed. Here's how to use the proxy:

## 🚀 Start the Proxy

**Option 1: Use the script (easiest)**
```bash
./start_proxy.sh
```

**Option 2: Manual start**
```bash
source venv/bin/activate
python3 ollama_proxy.py
```

You should see:
```
🚀 Starting Ollama proxy on http://localhost:5000
📝 Configure Cursor Base URL: http://localhost:5000/v1
🛑 Press Ctrl+C to stop
```

**Keep this terminal open!**

## 📝 Update Cursor Settings

1. **Open Cursor Settings**: `Cmd + Shift + J`
2. **Go to Models** section
3. **Find/edit `moviellm`**
4. **Base URL**: Change to `http://localhost:5000/v1`
   - This replaces the ngrok URL
   - No ngrok needed anymore!
5. **API Key**: Keep as `ollama`
6. **Click Save**

## ✅ What You Need Running

**Two terminals:**

1. **Terminal 1**: Ollama
   ```bash
   export OLLAMA_ORIGINS="*"
   ollama serve
   ```

2. **Terminal 2**: Proxy (NEW!)
   ```bash
   ./start_proxy.sh
   ```

**You can STOP ngrok now** - you don't need it anymore!

## 🧪 Test It

1. Open Cursor Chat: `Cmd + L`
2. Select `moviellm`
3. Try:
   ```
   Genre: Horror. Keywords: haunted typewriter, blood ink, failed writer.
   ```

## 🎉 Benefits

✅ **No ngrok needed** - Uses localhost  
✅ **Fixes compatibility errors** - Removes unsupported parameters  
✅ **Simpler** - Just two terminals  
✅ **More reliable** - No URL changes  

## 🆘 Troubleshooting

**"Address already in use" on port 5000?**
```bash
# Find what's using port 5000
lsof -i :5000

# Kill it if needed (replace PID with actual process ID)
kill -9 PID
```

**Proxy not starting?**
- Make sure Ollama is running first (Terminal 1)
- Check you're in the right directory: `cd /Users/sai/Documents/Finetuning`

**Still getting errors?**
- Verify Base URL in Cursor: `http://localhost:5000/v1`
- Make sure proxy is running (check Terminal 2)
- Try restarting the proxy

---

**Ready?** Start the proxy and update Cursor! 🚀
