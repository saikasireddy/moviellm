# Quick Start: MovieLLM in Cursor

## Current Status

✅ All services running:
- Ollama (port 11434)
- Proxy (port 5001)
- ngrok tunnel active

## Your ngrok URL

```
https://rocco-enterological-mya.ngrok-free.dev
```

## Configure Cursor NOW

1. **Open Cursor Settings**: `Cmd + Shift + J`
2. **Models section**
3. **Add/Edit moviellm**:

```
Model name: moviellm

Override OpenAI Base URL: ON

Base URL: https://rocco-enterological-mya.ngrok-free.dev/v1

API Key: ollama
```

4. **Save**

## Test It

1. Cursor Chat: `Cmd + L`
2. Select `moviellm`
3. Prompt:
```
Genre: Horror. Keywords: haunted typewriter, blood ink, failed writer.
```

## Why ngrok?

Cursor blocks localhost connections (SSRF protection). ngrok provides a public URL that Cursor allows.

## Keep Running

Leave these 3 terminals open:
1. Ollama (./start_ollama.sh)
2. Proxy (./start_proxy.sh)
3. ngrok (./start_ngrok.sh)

## If You Restart

If you close terminals and need to start again:

```bash
# Terminal 1
cd /Users/sai/Documents/Finetuning
./start_ollama.sh

# Terminal 2 (new terminal)
cd /Users/sai/Documents/Finetuning
./start_proxy.sh

# Terminal 3 (new terminal)
cd /Users/sai/Documents/Finetuning
./start_ngrok.sh
```

**Note**: Free ngrok URL may change on restart. Update Cursor Base URL if it does.

## Documentation

- `CURSOR_NGROK_SETUP.md` - Complete setup guide
- `CURSOR_TESTING_GUIDE.md` - Testing and troubleshooting
- `test_cursor_setup.sh` - Verify Ollama + proxy

## Quick Check

```bash
# Verify services
./test_cursor_setup.sh

# Test ngrok
curl https://rocco-enterological-mya.ngrok-free.dev/health
# Should return: {"status":"ok","proxy":"running"}
```

## Current Configuration Summary

| Service | Port  | URL                                           |
|---------|-------|-----------------------------------------------|
| Ollama  | 11434 | http://localhost:11434                        |
| Proxy   | 5001  | http://localhost:5001                         |
| ngrok   | 4040  | https://rocco-enterological-mya.ngrok-free.dev|
| Cursor  | -     | Use ngrok URL + /v1                           |
