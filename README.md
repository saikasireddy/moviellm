# Fine tuned llm into MovieLLM - AI Movie Plot Generator

Generate creative 200-300 word movie plots from genre and keywords using a fine-tuned Llama 3.1 8B model.

**Status:** ✅ Base model deployed and working
**Cost:** ~$1 for training data generation
**Deployment:** Local via Ollama + Cursor IDE integration

---

## Quick Demo

```bash
# Test locally
ollama run moviellm "Genre: Horror. Keywords: haunted typewriter, blood ink, failed writer."

# Or use the test script
python3 scripts/test_moviellm_local.py
```

---

## Project Status

✅ **Completed:**
- Base Llama 3.1 8B model deployed via Ollama
- Cursor IDE integration via ngrok
- Local testing tools
- Complete documentation

🔄 **Optional Next Steps:**
- Generate custom training data (100+ movie plots)
- Fine-tune model on your data
- Deploy fine-tuned GGUF model

---

## Usage

### Option 1: Local Testing (Simplest)

```bash
# Start Ollama
./scripts/start_ollama.sh

# Test the model
ollama run moviellm "Genre: Sci-Fi Noir. Keywords: rainy city, robot heart, detective."
```

### Option 2: Cursor IDE Integration

**Start all services:**
```bash
# Terminal 1: Start Ollama
./scripts/start_ollama.sh

# Terminal 2: Start proxy
./scripts/start_proxy.sh

# Terminal 3: Start ngrok
./scripts/start_ngrok.sh
```

**Configure Cursor:**
1. Open Settings: `Cmd + Shift + J`
2. Models → Add `moviellm`
3. Base URL: `https://YOUR-NGROK-URL/v1`
4. API Key: `ollama`

**See [docs/QUICK_START.md](docs/QUICK_START.md) for details.**

### Option 3: Python API

```python
import requests

response = requests.post(
    "http://localhost:5001/v1/chat/completions",
    json={
        "model": "moviellm",
        "messages": [
            {"role": "user", "content": "Genre: Action. Keywords: ticking bomb, skyscraper, elevator."}
        ],
        "stream": False
    }
)

print(response.json()["choices"][0]["message"]["content"])
```

---

## Project Structure

```
moviellm/
├── README.md                          # This file
├── Modelfile                          # Ollama model configuration
├── ollama_proxy.py                    # Flask proxy for Cursor integration
├── requirements.txt                   # Python dependencies
├── .gitignore                         # Git ignore rules
│
├── scripts/                           # Executable scripts
│   ├── start_ollama.sh               # Start Ollama with CORS
│   ├── start_proxy.sh                # Start Flask proxy
│   ├── start_ngrok.sh                # Start ngrok tunnel
│   ├── test_cursor_setup.sh          # Verify services
│   ├── test_moviellm_local.py        # Local testing script
│   ├── generate_movie_data.py        # Generate training data
│   ├── train.py                      # Fine-tuning script
│   ├── merge_lora.py                 # Merge LoRA weights
│   └── test_model.py                 # Validation script
│
├── docs/                              # Documentation
│   ├── QUICK_START.md                # Quick setup guide
│   ├── CURSOR_NGROK_SETUP.md         # Cursor integration guide
│   ├── LOCAL_TESTING.md              # Local testing guide
│   ├── CURSOR_TESTING_GUIDE.md       # Testing with Cursor
│   ├── MOVIELLM_GUIDE.md             # Complete fine-tuning guide
│   └── *.md                          # Other documentation
│
├── data/                              # Training data (gitignored)
├── outputs/                           # Training outputs (gitignored)
└── venv/                              # Python virtual environment (gitignored)
```

---

## Requirements

**For local testing:**
- Ollama
- Python 3.8+

**For Cursor integration:**
- Ollama
- Python 3.8+ with Flask
- ngrok (free account)

**For fine-tuning (optional):**
- Anthropic API key
- Google Colab (free GPU)
- HuggingFace account

---

## Installation

### 1. Clone and Setup

```bash
git clone <your-repo>
cd moviellm

# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Install Ollama

```bash
brew install ollama
```

### 3. Deploy Base Model

```bash
# The GGUF file should be in the root directory
ollama create moviellm -f Modelfile
```

### 4. Test It

```bash
# Quick test
ollama run moviellm "Genre: Horror. Keywords: abandoned asylum, lost memories, clock."

# Or use Python script
python3 scripts/test_moviellm_local.py
```

---

## Documentation

| Guide | Description |
|-------|-------------|
| [QUICK_START.md](docs/QUICK_START.md) | Fast setup for Cursor IDE |
| [LOCAL_TESTING.md](docs/LOCAL_TESTING.md) | Test MovieLLM locally |
| [CURSOR_NGROK_SETUP.md](docs/CURSOR_NGROK_SETUP.md) | Complete Cursor integration |
| [MOVIELLM_GUIDE.md](docs/MOVIELLM_GUIDE.md) | Full fine-tuning workflow |

---

## Example Prompts

```bash
# Horror
Genre: Horror. Keywords: haunted typewriter, blood ink, failed writer.

# Sci-Fi Noir
Genre: Sci-Fi Noir. Keywords: rainy city, robot heart, detective.

# Action
Genre: Action. Keywords: ticking bomb, skyscraper, elevator.

# Romance
Genre: Romance. Keywords: coffee shop, rain, second chance.

# Thriller
Genre: Thriller. Keywords: witness protection, false identity, conspiracy.
```

---

## Architecture

### Local Testing
```
User → Ollama (port 11434) → MovieLLM
```

### Cursor Integration
```
Cursor IDE → ngrok → Flask Proxy (port 5001) → Ollama (port 11434) → MovieLLM
```

**Why the proxy?**
- Cursor sends unsupported parameters (`tools`, `tool_choice`)
- Proxy removes them before forwarding to Ollama

**Why ngrok?**
- Cursor blocks localhost connections (SSRF protection)
- ngrok provides a public URL Cursor can access

---

## Helper Scripts

| Script | Purpose |
|--------|---------|
| `scripts/start_ollama.sh` | Start Ollama with CORS enabled |
| `scripts/start_proxy.sh` | Start Flask proxy on port 5001 |
| `scripts/start_ngrok.sh` | Start ngrok tunnel |
| `scripts/test_cursor_setup.sh` | Verify all services running |
| `scripts/test_moviellm_local.py` | Test model locally |

---

## Troubleshooting

**Services not running?**
```bash
./scripts/test_cursor_setup.sh
```

**Port conflicts?**
```bash
# Check what's using ports
lsof -i :11434  # Ollama
lsof -i :5001   # Proxy
lsof -i :4040   # ngrok
```

**Cursor errors?**
- See [docs/CURSOR_NGROK_SETUP.md](docs/CURSOR_NGROK_SETUP.md)
- Ensure Base URL includes `/v1` at the end
- Use ngrok HTTPS URL, not localhost

---

## Fine-Tuning (Optional)

To create a custom fine-tuned model:

1. **Generate training data:**
   ```bash
   export ANTHROPIC_API_KEY='sk-ant-...'
   python scripts/generate_movie_data.py
   ```

2. **Train on Google Colab:**
   - Use notebooks/train_colab.ipynb
   - Free T4 GPU runtime
   - 30-60 minutes

3. **Convert to GGUF:**
   ```bash
   python scripts/merge_lora.py
   # Follow MOVIELLM_GUIDE.md for conversion steps
   ```

4. **Deploy:**
   ```bash
   ollama create moviellm -f Modelfile
   ```

**See [docs/MOVIELLM_GUIDE.md](docs/MOVIELLM_GUIDE.md) for complete instructions.**

---

## Features

✅ **Cost-effective:** $1 for data generation, free training (Colab)
✅ **Offline:** Runs locally, no API costs
✅ **Fast:** Quantized to 4-5GB, runs on M1/M2 Macs
✅ **Flexible:** CLI, Python API, or Cursor IDE
✅ **Well-documented:** Complete guides and examples

---

## Success Criteria

Your model is working well if plots:
- Are 200-350 words
- Incorporate all keywords naturally
- Follow genre conventions
- Have coherent narratives

---

## License

Uses Meta's Llama 3.1 model. Review Meta's license before commercial use.

---

## Get Started

**Quick test:**
```bash
ollama run moviellm "Genre: Western. Keywords: outlaw, duel, frontier."
```

**Cursor integration:**
```bash
./scripts/start_ollama.sh    # Terminal 1
./scripts/start_proxy.sh     # Terminal 2
./scripts/start_ngrok.sh     # Terminal 3
# Then configure Cursor (see docs/QUICK_START.md)
```

**Fine-tuning:**
See [docs/MOVIELLM_GUIDE.md](docs/MOVIELLM_GUIDE.md)

---

🎬 Happy movie plot generating!
