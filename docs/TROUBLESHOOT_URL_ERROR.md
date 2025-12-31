# Troubleshooting "Invalid URL" Error

## 🔍 Common Causes

The "Invalid URL" error usually means:
1. **ngrok URL changed** (ngrok URLs change when restarted)
2. **Typo in the URL** (extra spaces, missing characters)
3. **Missing `/v1` at the end**
4. **ngrok stopped running**

## ✅ Quick Fix Steps

### Step 1: Check ngrok is Running

Look at your **ngrok terminal** (Terminal 2). You should see:
```
Forwarding   https://xxxx-xxxx-xxxx.ngrok-free.app -> http://localhost:11434
```

**If ngrok is NOT running:**
- Start it again: `ngrok http 11434 --host-header="localhost:11434"`
- Copy the NEW URL

### Step 2: Get the Current ngrok URL

1. Look at your **ngrok terminal window**
2. Find the line that says: `Forwarding   https://...`
3. **Copy the ENTIRE URL** (the part before `->`)

Example:
```
Forwarding   https://rocco-enterological-mya.ngrok-free.dev -> http://localhost:11434
                                   ↑ Copy this part
```

### Step 3: Verify URL Format

The URL should:
- ✅ Start with `https://`
- ✅ End with `/v1` when used in Cursor
- ✅ Have NO extra spaces
- ✅ Match exactly what ngrok shows

**Correct format:**
```
https://rocco-enterological-mya.ngrok-free.dev/v1
```

**Common mistakes:**
- ❌ Missing `/v1` at the end
- ❌ Extra spaces before/after
- ❌ Using `http://` instead of `https://`
- ❌ Old URL from before ngrok restart

### Step 4: Update Cursor Settings

1. **Open Cursor Settings**: `Cmd + Shift + J`
2. **Go to Models** section
3. **Find `moviellm`** and click to edit
4. **Base URL field**: 
   - Delete the old URL completely
   - Paste the NEW URL from ngrok
   - **Make sure it ends with `/v1`**
   - Example: `https://rocco-enterological-mya.ngrok-free.dev/v1`
5. **Click Save**

### Step 5: Test Again

1. Open Cursor Chat: `Cmd + L`
2. Select `moviellm` from dropdown
3. Try a simple prompt first:
   ```
   test
   ```

## 🔍 Verify Everything is Running

### Check Ollama (Terminal 1)
- Should show: `Listening on 127.0.0.1:11434`
- If not running, start it: `export OLLAMA_ORIGINS="*" && ollama serve`

### Check ngrok (Terminal 2)
- Should show: `Forwarding   https://...`
- Status should be: `online`
- If not running, start it: `ngrok http 11434 --host-header="localhost:11434"`

## 🧪 Test the URL Directly

You can test if the URL works:

```bash
curl https://YOUR-NGROK-URL.ngrok-free.dev/v1/models
```

Replace `YOUR-NGROK-URL` with your actual ngrok URL (without `/v1` in the curl command, but WITH `/v1` in Cursor).

If this works, you should see JSON with model information.

## ✅ Correct Configuration Checklist

- [ ] Ollama is running (Terminal 1)
- [ ] ngrok is running (Terminal 2) 
- [ ] Copied the CURRENT ngrok URL (check Terminal 2)
- [ ] Base URL in Cursor: `https://xxxx.ngrok-free.dev/v1`
- [ ] URL ends with `/v1`
- [ ] No extra spaces in the URL
- [ ] Using `https://` not `http://`
- [ ] API Key is set to: `ollama`
- [ ] "Override OpenAI Base URL" is ON
- [ ] Clicked Save in Cursor

## 🆘 Still Not Working?

1. **Restart everything:**
   - Stop Ollama (Ctrl+C in Terminal 1)
   - Stop ngrok (Ctrl+C in Terminal 2)
   - Restart Ollama: `export OLLAMA_ORIGINS="*" && ollama serve`
   - Restart ngrok: `ngrok http 11434 --host-header="localhost:11434"`
   - Copy the NEW ngrok URL
   - Update Cursor with the NEW URL

2. **Try localhost instead** (if Cursor is on the same Mac):
   - Base URL: `http://localhost:11434/v1`
   - This skips ngrok entirely

3. **Check Cursor logs:**
   - Look for error messages in Cursor's developer console
   - Might give more details about the error

## 💡 Pro Tip

ngrok URLs change every time you restart ngrok. If you restart ngrok, you MUST update Cursor with the new URL!

---

**Quick Fix:** Check your ngrok terminal, copy the current URL, make sure it ends with `/v1`, and update Cursor!
