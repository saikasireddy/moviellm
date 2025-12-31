# MovieLLM + Cursor Setup with ngrok

## Why ngrok is Required

Cursor IDE blocks connections to private IPs (localhost, 127.0.0.1) for security reasons (SSRF protection). To use a local model like MovieLLM with Cursor, you need a public URL via ngrok.

**Error without ngrok:**
```
"ssrf_blocked","message":"connection to private IP is blocked"
```

## Architecture

```
┌─────────────────┐
│   Cursor IDE    │
└────────┬────────┘
         │ HTTPS (public URL)
         ▼
┌─────────────────┐
│     ngrok       │  https://xxx.ngrok-free.dev
│  (Port 4040)    │
└────────┬────────┘
         │ HTTP (localhost:5001)
         ▼
┌─────────────────┐
│  Flask Proxy    │  (Port 5001)
│  Removes tools  │
└────────┬────────┘
         │ HTTP (localhost:11434)
         ▼
┌─────────────────┐
│     Ollama      │  (Port 11434)
│    moviellm     │
└─────────────────┘
```

## Complete Setup (3 Terminals)

### Terminal 1: Start Ollama
```bash
cd /Users/sai/Documents/Finetuning
./start_ollama.sh
```

**Keep running.** You should see:
- OLLAMA_ORIGINS enabled
- Listening on 127.0.0.1:11434

### Terminal 2: Start Proxy
```bash
cd /Users/sai/Documents/Finetuning
./start_proxy.sh
```

**Keep running.** You should see:
- Proxy running on http://localhost:5001

### Terminal 3: Start ngrok
```bash
cd /Users/sai/Documents/Finetuning
./start_ngrok.sh
```

**Keep running.** You should see output like:
```
Forwarding   https://xxx-xxx-xxx.ngrok-free.dev -> http://localhost:5001
```

**Copy the https:// URL** (e.g., `https://rocco-enterological-mya.ngrok-free.dev`)

## Configure Cursor

1. **Open Cursor Settings**: `Cmd + Shift + J`
2. **Go to Models** section
3. **Add/Edit moviellm**:
   - Model name: `moviellm`
   - Override OpenAI Base URL: **ON**
   - Base URL: `https://YOUR-NGROK-URL.ngrok-free.dev/v1`
     - Use YOUR actual ngrok URL
     - Must be HTTPS
     - Must include `/v1` at the end
   - API Key: `ollama`
4. **Click Save**

### Example Configuration

If your ngrok URL is `https://rocco-enterological-mya.ngrok-free.dev`:

```
Base URL: https://rocco-enterological-mya.ngrok-free.dev/v1
```

## Test in Cursor

1. Open Cursor Chat: `Cmd + L`
2. Select `moviellm` from dropdown
3. Try:
```
Genre: Horror. Keywords: haunted typewriter, blood ink, failed writer.
```

## Quick Status Check

```bash
./test_cursor_setup.sh
```

This verifies:
- ✅ Ollama running (port 11434)
- ✅ Proxy running (port 5001)
- ✅ Proxy health check
- ✅ moviellm model exists

Note: This script doesn't check ngrok. To verify ngrok:
```bash
curl https://YOUR-NGROK-URL/health
```

Should return: `{"status":"ok","proxy":"running"}`

## Current ngrok URL

Your current ngrok URL is:
```
https://rocco-enterological-mya.ngrok-free.dev
```

Use in Cursor as:
```
https://rocco-enterological-mya.ngrok-free.dev/v1
```

## Important Notes

### ngrok URL Changes

**Free ngrok URLs change when you restart ngrok.** If you stop and restart ngrok, you'll get a new URL and must update Cursor settings.

**To keep the same URL:**
- Keep ngrok running
- Don't stop Terminal 3

**If ngrok restarts:**
1. Check new URL: `curl -s http://localhost:4040/api/tunnels | grep public_url`
2. Update Cursor Base URL with the new URL

### Port 5001 vs 5000

We use port 5001 because macOS ControlCenter uses port 5000 for AirPlay Receiver. Don't change this back to 5000.

### Free vs Paid ngrok

**Free tier:**
- URL changes on restart
- Connection warnings for users
- Good for development

**Paid tier ($8/month):**
- Static domain (URL never changes)
- No warnings
- Better for regular use

## Troubleshooting

### Error: "ssrf_blocked"

**Cause**: Using localhost instead of ngrok URL.

**Fix**: Make sure Cursor Base URL uses the ngrok HTTPS URL, not localhost.

### Error: "Invalid URL"

**Cause**: Malformed URL or missing `/v1`.

**Fix**:
- Use full URL: `https://xxx.ngrok-free.dev/v1`
- Include `/v1` at the end
- Use `https://` not `http://`

### Error: "Failed to connect"

**Cause**: ngrok not running or URL changed.

**Fix**:
1. Check ngrok is running: `lsof -i :4040`
2. Get current URL: `curl -s http://localhost:4040/api/tunnels | grep public_url`
3. Update Cursor with current URL

### ngrok Warning Page

When first connecting, ngrok shows a warning page. Click "Visit Site" to proceed. This is normal for free ngrok.

## Daily Workflow

### Startup (3 terminals)
```bash
# Terminal 1
./start_ollama.sh

# Terminal 2
./start_proxy.sh

# Terminal 3
./start_ngrok.sh
# Copy the ngrok URL
# Update Cursor if URL changed
```

### Shutdown
Press `Ctrl+C` in all three terminals.

### Keep Same URL
Leave all three terminals running. Your Mac can sleep, but the processes will stop.

## Alternatives

If ngrok is inconvenient, alternatives include:

1. **Use Cursor's built-in models** - No local setup needed
2. **Use OpenAI API** - Pay per use
3. **Use Ollama CLI** - Test models in terminal instead of Cursor
4. **Paid ngrok** - Get static URL ($8/month)
5. **Self-hosted tunnel** - Advanced (Cloudflare Tunnel, etc.)

For this project, ngrok free tier works fine for testing.

## Files Reference

- `start_ollama.sh` - Start Ollama with CORS
- `start_proxy.sh` - Start proxy on port 5001
- `start_ngrok.sh` - Start ngrok tunnel
- `test_cursor_setup.sh` - Verify Ollama + proxy (not ngrok)
- `ollama_proxy.py` - Proxy that removes unsupported parameters
- `Modelfile` - moviellm model configuration

## Support

Visit ngrok dashboard: http://localhost:4040

Shows:
- Current tunnel URL
- Request logs
- Connection stats
