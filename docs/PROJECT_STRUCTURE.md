# MovieLLM Project Structure

This document explains the organization of the MovieLLM project.

## Directory Layout

```
moviellm/
├── .gitignore                         # Git ignore rules
├── README.md                          # Main project documentation
├── Modelfile                          # Ollama model configuration
├── ollama_proxy.py                    # Flask proxy for Cursor integration
├── requirements.txt                   # Python dependencies
├── llama-3.1-8b-instruct.Q4_K_M.gguf  # Model file (gitignored)
│
├── scripts/                           # All executable scripts
│   ├── start_ollama.sh               # Start Ollama with CORS
│   ├── start_proxy.sh                # Start Flask proxy on port 5001
│   ├── start_ngrok.sh                # Start ngrok tunnel
│   ├── test_cursor_setup.sh          # Verify all services
│   ├── test_moviellm_local.py        # Local testing script
│   ├── generate_movie_data.py        # Generate training data with Claude
│   ├── generate_movie_data_local.py  # Generate data locally
│   ├── train.py                      # Fine-tuning script for Colab
│   ├── merge_lora.py                 # Merge LoRA weights with base
│   └── test_model.py                 # Validation script
│
├── docs/                              # All documentation
│   ├── QUICK_START.md                # Quick setup guide
│   ├── CURSOR_NGROK_SETUP.md         # Complete Cursor integration
│   ├── LOCAL_TESTING.md              # Local testing methods
│   ├── CURSOR_TESTING_GUIDE.md       # Testing with Cursor
│   ├── MOVIELLM_GUIDE.md             # Complete fine-tuning guide
│   ├── CHECK_PROXY_STATUS.md         # Proxy status checking
│   ├── PROXY_SETUP.md                # Proxy setup details
│   ├── TROUBLESHOOT_URL_ERROR.md     # URL error troubleshooting
│   └── PROJECT_STRUCTURE.md          # This file
│
├── configs/                           # Configuration files
│   └── config.yaml                   # Training configuration
│
├── notebooks/                         # Jupyter notebooks
│   └── train_colab.ipynb             # Google Colab training notebook
│
├── deployment/                        # Deployment files (if needed)
│
├── data/                              # Training data (gitignored)
│   ├── train.jsonl                   # Training dataset (80%)
│   └── validation.jsonl              # Validation dataset (20%)
│
├── outputs/                           # Training outputs (gitignored)
│   └── moviellm_adapter/             # LoRA adapter weights
│
└── venv/                              # Python virtual environment (gitignored)
```

## File Descriptions

### Root Files

**README.md**
- Main project documentation
- Quick start guide
- Installation instructions
- Example usage

**.gitignore**
- Ignores large model files (*.gguf)
- Ignores Python virtual environment
- Ignores training outputs
- Ignores system files

**Modelfile**
- Ollama model configuration
- Points to the GGUF model file
- Defines model parameters (temperature, etc.)

**ollama_proxy.py**
- Flask proxy for Cursor integration
- Removes unsupported parameters (tools, tool_choice)
- Forwards requests to Ollama
- Provides health check endpoint

**requirements.txt**
- Python dependencies
- Flask for proxy
- requests for API calls
- anthropic for training data generation
- Other ML libraries

**llama-3.1-8b-instruct.Q4_K_M.gguf**
- Quantized Llama 3.1 model
- 4-bit quantization (Q4_K_M)
- ~4.5GB size
- Gitignored (too large for Git)

### scripts/

**Startup Scripts:**
- `start_ollama.sh` - Starts Ollama with CORS enabled
- `start_proxy.sh` - Starts Flask proxy on port 5001
- `start_ngrok.sh` - Starts ngrok tunnel for Cursor

**Testing Scripts:**
- `test_cursor_setup.sh` - Verifies all services are running
- `test_moviellm_local.py` - Tests model via proxy and Ollama

**Training Scripts:**
- `generate_movie_data.py` - Generates training data with Claude API
- `generate_movie_data_local.py` - Generates data locally
- `train.py` - Fine-tuning script (runs on Google Colab)
- `merge_lora.py` - Merges LoRA weights with base model
- `test_model.py` - Validates fine-tuned model

### docs/

**Setup Guides:**
- `QUICK_START.md` - Fastest way to get started with Cursor
- `CURSOR_NGROK_SETUP.md` - Complete Cursor integration guide
- `LOCAL_TESTING.md` - How to test MovieLLM locally

**Reference:**
- `MOVIELLM_GUIDE.md` - Complete fine-tuning workflow
- `CURSOR_TESTING_GUIDE.md` - Testing with Cursor IDE
- `CHECK_PROXY_STATUS.md` - How to check proxy status
- `PROXY_SETUP.md` - Proxy setup details
- `TROUBLESHOOT_URL_ERROR.md` - URL error troubleshooting
- `PROJECT_STRUCTURE.md` - This file

## Gitignored Items

The following are excluded from Git:

**Large Files:**
- `*.gguf` - Model files (4-5GB each)
- `*.bin`, `*.safetensors`, `*.pt`, `*.pth` - Other model formats

**Generated Content:**
- `venv/` - Python virtual environment
- `__pycache__/`, `*.pyc` - Python cache
- `data/` - Training data (optional, can be committed)
- `outputs/` - Training outputs

**System Files:**
- `.DS_Store` - macOS metadata
- `.vscode/`, `.idea/` - IDE settings
- `.claude/` - Claude Code plans

**Temporary:**
- `*.log` - Log files
- `.cache/` - Cache directories
- `/tmp/` - Temporary files

## What to Commit

✅ **Commit these:**
- README.md
- .gitignore
- Modelfile
- ollama_proxy.py
- requirements.txt
- scripts/ (all scripts)
- docs/ (all documentation)
- configs/config.yaml
- notebooks/train_colab.ipynb

❌ **Don't commit:**
- *.gguf files (too large)
- venv/ directory
- data/ directory (optional)
- outputs/ directory
- System files (.DS_Store, etc.)

## Getting Started After Clone

```bash
# 1. Clone the repository
git clone <your-repo>
cd moviellm

# 2. Create virtual environment
python3 -m venv venv
source venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Download the model (one of these methods):
# Option A: From your source
# Copy llama-3.1-8b-instruct.Q4_K_M.gguf to the root directory

# Option B: Fine-tune your own
# Follow docs/MOVIELLM_GUIDE.md

# 5. Deploy to Ollama
ollama create moviellm -f Modelfile

# 6. Test it
python3 scripts/test_moviellm_local.py
```

## Port Usage

| Service | Port | Purpose |
|---------|------|---------|
| Ollama | 11434 | Model server |
| Flask Proxy | 5001 | Cursor compatibility layer |
| ngrok | 4040 | Tunnel dashboard |
| ngrok public | - | HTTPS tunnel to proxy |

## Architecture Diagrams

### Local Testing
```
Terminal → Ollama (11434) → MovieLLM
```

### Cursor Integration
```
Cursor → ngrok (HTTPS) → Flask Proxy (5001) → Ollama (11434) → MovieLLM
```

## Maintenance

**Updating scripts:**
- All scripts are in `scripts/`
- Make them executable: `chmod +x scripts/*.sh`

**Updating documentation:**
- All docs are in `docs/`
- Update README.md for major changes
- Update specific guides for detailed changes

**Updating model:**
- Replace GGUF file in root
- Update Modelfile if needed
- Run: `ollama rm moviellm && ollama create moviellm -f Modelfile`

## Clean Repository Checklist

Before pushing to Git:

- [ ] Remove large model files (or ensure .gitignore works)
- [ ] Remove virtual environment
- [ ] Remove temporary files
- [ ] Verify .gitignore is comprehensive
- [ ] Update README.md
- [ ] Organize scripts in scripts/
- [ ] Organize docs in docs/
- [ ] Commit with descriptive message

## Size Expectations

**After clone (without model):** ~100 KB
**With model:** ~4.5 GB (not in Git)
**With training data:** +10-50 MB (optional)
**With outputs:** +5-10 GB (gitignored)

Keep the repository clean by excluding generated files!
