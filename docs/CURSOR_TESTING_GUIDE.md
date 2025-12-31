# MovieLLM Testing Guide for Cursor IDE

Complete guide to test MovieLLM integration with Cursor IDE.

## Quick Start

### 1. Start Services

You need two services running:

**Terminal 1 - Start Ollama:**
```bash
cd /Users/sai/Documents/Finetuning
./start_ollama.sh
```

Keep this terminal open. You should see:
- OLLAMA_ORIGINS enabled
- Listening on 127.0.0.1:11434
- Metal (Apple M4) detected

**Terminal 2 - Start Proxy:**
```bash
cd /Users/sai/Documents/Finetuning
./start_proxy.sh
```

Keep this terminal open. You should see:
- Starting Ollama proxy on http://localhost:5001
- Configure Cursor Base URL: http://localhost:5001/v1

### 2. Verify Setup

Run the verification script:
```bash
./test_cursor_setup.sh
```

All checks should pass (green checkmarks).

### 3. Configure Cursor

1. Open Cursor Settings: `Cmd + Shift + J`
2. Go to **Models** section
3. Click **Add model** (or edit existing `moviellm`)
4. Configure:
   - **Model name**: `moviellm`
   - **Override OpenAI Base URL**: Toggle **ON**
   - **Base URL**: `http://localhost:5001/v1`
     - IMPORTANT: Port 5001 (not 5000)
     - IMPORTANT: Must include `/v1` at the end
   - **API Key**: `ollama`
5. Click **Save**

### 4. Test in Cursor

1. Open Cursor Chat: `Cmd + L`
2. Select `moviellm` from the model dropdown
3. Try these test prompts:

#### Test 1: Horror
```
Genre: Horror. Keywords: haunted typewriter, blood ink, failed writer.
```

#### Test 2: Sci-Fi Noir
```
Genre: Sci-Fi Noir. Keywords: rainy city, robot heart, detective.
```

#### Test 3: Action
```
Genre: Action. Keywords: ticking bomb, skyscraper, elevator.
```

## Expected Behavior

MovieLLM should:
- Generate a complete movie plot
- Incorporate all provided keywords naturally
- Follow genre conventions
- Have proper narrative structure (setup, conflict, resolution)
- Be creative and engaging

## Architecture Overview

```
┌─────────────────┐
│   Cursor IDE    │
└────────┬────────┘
         │ http://localhost:5001/v1
         ▼
┌─────────────────┐
│  Flask Proxy    │  (Port 5001)
│  Removes:       │
│  - tools        │
│  - tool_choice  │
└────────┬────────┘
         │ http://localhost:11434/v1
         ▼
┌─────────────────┐
│   Ollama        │  (Port 11434)
│  Model:         │
│  - moviellm     │
└─────────────────┘
```

### Why Port 5001?

macOS ControlCenter uses port 5000 for AirPlay Receiver, so we use port 5001 to avoid conflicts.

### Why Use a Proxy?

Cursor sends `tools` and `tool_choice` parameters that Ollama doesn't support. The proxy removes these before forwarding requests to Ollama.

## Troubleshooting

### Error: "Invalid URL"

**Cause**: Cursor is configured with the wrong URL.

**Fix**:
1. Open Cursor Settings (`Cmd + Shift + J`)
2. Verify Base URL is **exactly**: `http://localhost:5001/v1`
3. Common mistakes:
   - Using port 5000 instead of 5001
   - Missing `/v1` at the end
   - Using https instead of http
   - Extra spaces

### Error: "Connection refused"

**Cause**: Proxy or Ollama is not running.

**Fix**:
1. Run `./test_cursor_setup.sh` to check status
2. Start missing service:
   - Ollama: `./start_ollama.sh`
   - Proxy: `./start_proxy.sh`

### Port 5001 Already in Use

**Check what's using it:**
```bash
lsof -i :5001
```

**Kill the process:**
```bash
kill -9 <PID>
```

Then restart the proxy:
```bash
./start_proxy.sh
```

### Model Not Found

**Check if moviellm exists:**
```bash
ollama list
```

**If not listed, create it:**
```bash
ollama create moviellm -f Modelfile
```

### Proxy Health Check Fails

**Test manually:**
```bash
curl http://localhost:5001/health
```

**Should return:**
```json
{"status":"ok","proxy":"running"}
```

**If not working:**
1. Stop the proxy: `Ctrl+C` in Terminal 2
2. Check logs for errors
3. Restart: `./start_proxy.sh`

### Ollama Not Responding

**Check if running:**
```bash
lsof -i :11434
```

**Check Ollama logs** in Terminal 1 for errors.

**Restart Ollama:**
```bash
# Stop (Ctrl+C in Terminal 1)
# Start again
./start_ollama.sh
```

## Helper Scripts

### start_ollama.sh
Starts Ollama with CORS enabled. Checks if already running.

### start_proxy.sh
Starts the Flask proxy on port 5001. Activates virtual environment automatically.

### test_cursor_setup.sh
Comprehensive verification script that checks:
- Ollama is running (port 11434)
- Proxy is running (port 5001)
- Proxy health endpoint responds
- moviellm model exists

Run this anytime to verify your setup.

## File Locations

- **Proxy script**: `/Users/sai/Documents/Finetuning/ollama_proxy.py`
- **Model config**: `/Users/sai/Documents/Finetuning/Modelfile`
- **Startup scripts**: `/Users/sai/Documents/Finetuning/*.sh`
- **Model location**: `~/.ollama/models/`

## Common Workflows

### Daily Startup
```bash
# Terminal 1
cd /Users/sai/Documents/Finetuning
./start_ollama.sh

# Terminal 2 (new terminal)
cd /Users/sai/Documents/Finetuning
./start_proxy.sh

# Verify
./test_cursor_setup.sh
```

### Quick Status Check
```bash
./test_cursor_setup.sh
```

### Shutdown
```bash
# Terminal 1: Ctrl+C (stop Ollama)
# Terminal 2: Ctrl+C (stop proxy)
```

### Update Model After Fine-tuning
```bash
# Stop Ollama (Ctrl+C in Terminal 1)
ollama rm moviellm
ollama create moviellm -f Modelfile
# Restart Ollama
./start_ollama.sh
```

## Test Prompts Library

### Genre: Horror
```
Genre: Horror. Keywords: haunted typewriter, blood ink, failed writer.
Genre: Horror. Keywords: abandoned asylum, lost memories, ticking clock.
Genre: Horror. Keywords: mirror dimension, doppelganger, family secret.
```

### Genre: Sci-Fi
```
Genre: Sci-Fi Noir. Keywords: rainy city, robot heart, detective.
Genre: Sci-Fi. Keywords: time loop, quantum computer, last scientist.
Genre: Sci-Fi. Keywords: AI uprising, human colony, distress signal.
```

### Genre: Action
```
Genre: Action. Keywords: ticking bomb, skyscraper, elevator.
Genre: Action. Keywords: stolen data, chase scene, double agent.
Genre: Action. Keywords: hijacked plane, undercover cop, final showdown.
```

### Genre: Romance
```
Genre: Romance. Keywords: coffee shop, rain, second chance.
Genre: Romance. Keywords: summer festival, childhood friends, confession.
```

### Genre: Thriller
```
Genre: Thriller. Keywords: witness protection, false identity, conspiracy.
Genre: Thriller. Keywords: missing person, dark web, countdown.
```

## Next Steps

1. Test basic functionality with provided prompts
2. Try custom prompts with different genres and keywords
3. When ready, proceed to fine-tuning with your 100 movie plots
4. After fine-tuning, update the model and test improvements

## Support

If you encounter issues not covered here:
1. Check the logs in both terminal windows
2. Run `./test_cursor_setup.sh` for diagnostics
3. Verify all files are in the correct location
4. Check port availability with `lsof -i :5001` and `lsof -i :11434`
