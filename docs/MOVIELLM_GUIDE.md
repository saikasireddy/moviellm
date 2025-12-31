# MovieLLM - Complete Implementation Guide

A step-by-step guide to fine-tune Llama 3.1 8B for generating movie plots from genre and keywords, deployed locally via Ollama.

## Quick Start Summary

**Total Cost:** $1-5 (well under $20 budget)
**Total Time:** 6-8 hours active work + 30-60 min training
**Result:** Offline movie plot generator running on your Mac

---

## Prerequisites

1. **Anthropic API Key** for data generation
   - Sign up at https://console.anthropic.com
   - Create API key
   - Set environment variable: `export ANTHROPIC_API_KEY='your-key'`

2. **HuggingFace Account** for Llama 3.1 access
   - Create account at https://huggingface.co
   - Accept Llama 3.1 license: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
   - Create access token: https://huggingface.co/settings/tokens

3. **Google Colab** (free) for GPU training
   - No account needed for free tier
   - GPU runtime sufficient for training

4. **Ollama** for local deployment
   - Install: `brew install ollama`

---

## Step-by-Step Workflow

### Phase 1: Data Generation (1-2 hours)

Generate 100 synthetic movie plot examples using Claude.

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Set your Anthropic API key
export ANTHROPIC_API_KEY='sk-ant-...'

# 3. Generate dataset
python scripts/generate_movie_data.py
```

**What this does:**
- Generates 100 movie plot examples (80 train, 20 validation)
- Covers 10 diverse genres (Sci-Fi, Noir, Horror, etc.)
- Each plot is 200-300 words with genre-specific keywords
- Saves to `data/train.jsonl` and `data/validation.jsonl`
- **Cost:** ~$0.50 using Claude Haiku 4.5

**Output:**
```
data/
├── train.jsonl        # 80 training examples
└── validation.jsonl   # 20 validation examples
```

**Sample data format:**
```json
{
  "prompt": "Genre: Cyberpunk. Keywords: neural implant, corporate espionage, hacker",
  "target": "In the neon-soaked streets of New Shanghai..."
}
```

---

### Phase 2: Training on Google Colab (30-60 min)

Train Llama 3.1 8B using LoRA on Colab's free T4 GPU.

**Steps:**

1. **Open Google Colab**
   - Go to https://colab.research.google.com
   - Upload `notebooks/train_colab.ipynb`
   - Set runtime to GPU (Runtime → Change runtime type → GPU)

2. **Upload Files**
   - Run cells 1-3 in the notebook
   - Upload when prompted:
     - `data/train.jsonl`
     - `data/validation.jsonl`
     - `scripts/train.py`
     - `configs/config.yaml`

3. **Login to HuggingFace**
   - Run cell 5
   - Paste your HuggingFace token

4. **Start Training**
   - Run cell 6
   - Training will take 30-60 minutes
   - Monitor the loss curves

5. **Download Model**
   - Run cell 7
   - Downloads `moviellm_adapter.zip` (LoRA weights)

**What this does:**
- Fine-tunes Llama 3.1 8B using 4-bit quantization + LoRA
- Uses only ~5-6GB VRAM (fits on free T4)
- Trains for 5 epochs with early stopping
- Optimized to prevent overfitting on 100 examples
- **Cost:** FREE (using Colab's free GPU)

**Training parameters:**
- LoRA rank: 8 (prevents overfitting)
- Learning rate: 5e-5 (low for stability)
- Batch size: 1, gradient accumulation: 8
- Early stopping patience: 3
- Validation every 20 steps

---

### Phase 3: Model Conversion (1-2 hours)

Convert LoRA weights to GGUF format for Ollama.

**Step 3.1: Extract and Merge LoRA Weights**

```bash
# 1. Extract downloaded zip
unzip moviellm_adapter.zip -d outputs/

# 2. Merge LoRA with base model
python scripts/merge_lora.py \
  --adapter-path outputs/moviellm \
  --output-path merged_model
```

This creates a standalone model in `merged_model/` directory.

**Step 3.2: Install llama.cpp**

```bash
# Clone llama.cpp repository
git clone https://github.com/ggml-org/llama.cpp
cd llama.cpp

# Build tools
make

cd ..
```

**Step 3.3: Convert to GGUF**

```bash
# Convert HuggingFace model to GGUF format
python llama.cpp/convert_hf_to_gguf.py merged_model \
  --outfile moviellm-f16.gguf \
  --outtype f16
```

**Step 3.4: Quantize**

```bash
# Quantize to Q4_K_M (recommended: 4.5GB, good quality)
./llama.cpp/llama-quantize \
  moviellm-f16.gguf \
  deployment/moviellm-q4_k_m.gguf \
  Q4_K_M

# Optional: Q5_K_M for higher quality (5.5GB)
# ./llama.cpp/llama-quantize \
#   moviellm-f16.gguf \
#   deployment/moviellm-q5_k_m.gguf \
#   Q5_K_M
```

**File sizes:**
- `moviellm-f16.gguf`: ~16GB (unquantized)
- `moviellm-q4_k_m.gguf`: ~4.5GB (recommended)
- `moviellm-q5_k_m.gguf`: ~5.5GB (higher quality)

---

### Phase 4: Ollama Deployment (30 min)

Import the quantized model into Ollama for local inference.

```bash
# 1. Make sure Ollama is running
ollama serve  # Run in a separate terminal if needed

# 2. Import model
cd deployment
ollama create moviellm -f Modelfile

# 3. Test the model
ollama run moviellm "Genre: Sci-Fi. Keywords: time travel, paradox, quantum"
```

**What this does:**
- Imports the quantized GGUF model into Ollama
- Configures Llama 3.1 chat template
- Sets inference parameters (temperature 0.8, top_p 0.9)
- Creates a local model you can use offline forever

**Usage examples:**

```bash
# Generate a noir plot
ollama run moviellm "Genre: Film Noir. Keywords: detective, rain, betrayal"

# Generate a cyberpunk plot
ollama run moviellm "Genre: Cyberpunk. Keywords: AI, rebellion, neon city"

# Generate a fantasy plot
ollama run moviellm "Genre: Fantasy Epic. Keywords: prophecy, dragon, quest"
```

---

### Phase 5: Validation (1 hour)

Test the model's quality across different genres.

```bash
# Run automated test suite
python scripts/test_model.py
```

**What this tests:**
- 10 different genre prompts
- Word count validation (200-350 words)
- Keyword incorporation
- Coherence and quality

**Success criteria:**
- ✅ 80%+ plots are 200-350 words
- ✅ 70%+ plots incorporate 50%+ of keywords
- ✅ Plots match requested genre
- ✅ Coherent narrative structure

---

## Project Structure

```
Finetuning/
├── configs/
│   └── config.yaml                 # Training configuration
├── data/
│   ├── train.jsonl                 # Generated training data
│   └── validation.jsonl            # Generated validation data
├── deployment/
│   ├── Modelfile                   # Ollama model configuration
│   └── moviellm-q4_k_m.gguf       # Quantized model (after conversion)
├── notebooks/
│   └── train_colab.ipynb          # Google Colab training notebook
├── scripts/
│   ├── generate_movie_data.py     # Data generation using Claude
│   ├── train.py                   # Training script (LoRA + 4-bit)
│   ├── merge_lora.py              # Merge LoRA with base model
│   └── test_model.py              # Validation script
├── outputs/
│   └── moviellm/                  # Training checkpoints (after training)
├── merged_model/                  # Merged model (after merge)
├── requirements.txt               # Python dependencies
└── MOVIELLM_GUIDE.md             # This file
```

---

## Troubleshooting

### Data Generation Issues

**Problem:** API rate limit errors
**Solution:** Script includes 12-second delays (5 req/min). Wait and retry.

**Problem:** Word count outside 200-300 range
**Solution:** Script automatically retries up to 3 times per example.

### Training Issues

**Problem:** Colab session timeout
**Solution:** Training saves checkpoints every 20 steps. Can resume from checkpoint.

**Problem:** Out of memory on Colab
**Solution:** Our config uses 4-bit quantization and fits on T4. If issues persist:
- Reduce `per_device_train_batch_size` to 1 (already default)
- Reduce `max_seq_length` to 512

**Problem:** Overfitting (train loss << validation loss)
**Solution:** Implemented mitigations:
- Early stopping (patience=3)
- Low learning rate (5e-5)
- High dropout (0.1)
- Lower LoRA rank (8)

### Conversion Issues

**Problem:** llama.cpp conversion fails
**Solution:**
- Make sure you have Python 3.8+
- Install required packages: `pip install torch transformers`
- Use latest llama.cpp: `git pull` in llama.cpp directory

### Ollama Issues

**Problem:** Model not generating text
**Solution:**
- Check Modelfile template format
- Verify GGUF file path in Modelfile
- Test with: `ollama run moviellm "test prompt"`

**Problem:** Poor quality outputs
**Solution:**
- Adjust temperature (0.7-0.9 for creativity)
- Try higher quantization (Q5_K_M instead of Q4_K_M)
- Retrain with more epochs or better data

---

## Cost Breakdown

| Item | Estimated Cost | Notes |
|------|----------------|-------|
| Claude API (data generation) | $0.50-1.00 | 100 examples via Haiku 4.5 |
| Google Colab GPU | **FREE** | Free T4 GPU sufficient |
| Model conversion | **FREE** | Local tools |
| Ollama deployment | **FREE** | Local inference |
| **Total** | **$0.50-1.00** | 95% under budget! |

---

## Optimization Ideas

If you want to spend more of your $20 budget for better results:

### 1. Better Data Quality (+$3)
```bash
# Use Claude Sonnet instead of Haiku
# Edit scripts/generate_movie_data.py, line 139:
# Change: model="claude-haiku-4.5-20250929"
# To: model="claude-sonnet-4-5-20250929"
```

### 2. More Training Data (+$1)
```bash
# Generate 200 examples instead of 100
# Edit scripts/generate_movie_data.py
# Double the genre counts in GENRE_DISTRIBUTION
```

### 3. Longer Training (+$0)
```bash
# Edit configs/config.yaml
# Change: num_train_epochs: 5
# To: num_train_epochs: 10
```

### 4. Higher Quality Quantization (+$0)
```bash
# Use Q5_K_M instead of Q4_K_M
# Larger file (5.5GB vs 4.5GB) but better quality
```

---

## Next Steps After MVP

Once you have a working model:

1. **Expand Dataset**
   - Generate 500-1000 examples
   - Add more subgenres
   - Include plot twists and character arcs

2. **Multi-task Training**
   - Add character descriptions
   - Generate dialogue snippets
   - Create screenplay formatting

3. **Web Interface**
   - Build Streamlit app
   - Add plot history
   - Enable iterative refinement

4. **Evaluation**
   - Human quality assessment
   - Compare vs GPT-4 plots
   - Genre-specific metrics

---

## API Usage Examples

### Python (via Ollama Python library)

```bash
pip install ollama
```

```python
import ollama

response = ollama.chat(
    model='moviellm',
    messages=[{
        'role': 'user',
        'content': 'Genre: Thriller. Keywords: conspiracy, whistleblower, paranoia'
    }]
)

print(response['message']['content'])
```

### Command Line

```bash
# Single query
ollama run moviellm "Genre: Horror. Keywords: isolation, madness, cabin"

# Interactive mode
ollama run moviellm
```

### REST API

```bash
curl http://localhost:11434/api/generate -d '{
  "model": "moviellm",
  "prompt": "Genre: Western. Keywords: revenge, duel, desert"
}'
```

---

## Technical Details

### Model Architecture
- **Base:** Llama 3.1 8B Instruct
- **Fine-tuning:** LoRA (rank=8, alpha=16)
- **Target modules:** q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj
- **Quantization:** 4-bit NF4 during training, Q4_K_M for deployment

### Training Strategy
- **Dataset:** 80 train, 20 validation
- **Epochs:** 5 (with early stopping)
- **Batch size:** Effective 8 (1 per device × 8 accumulation)
- **Learning rate:** 5e-5 with warmup
- **Regularization:** Weight decay 0.01, LoRA dropout 0.1

### Inference Configuration
- **Context:** 2048 tokens
- **Temperature:** 0.8 (creative but coherent)
- **Top-p:** 0.9
- **Max tokens:** 400 (~300 words)

---

## Resources

- [Llama 3.1 Model Card](https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct)
- [LoRA Paper](https://arxiv.org/abs/2106.09685)
- [Ollama Documentation](https://docs.ollama.com)
- [llama.cpp GitHub](https://github.com/ggml-org/llama.cpp)
- [Anthropic API Docs](https://docs.anthropic.com)

---

## License

This project fine-tunes Meta's Llama 3.1 model. Please review Meta's license agreement for Llama 3.1 before using this commercially.

---

## Support

If you encounter issues:

1. Check the Troubleshooting section above
2. Verify all prerequisites are installed
3. Review the error messages carefully
4. Check that API keys are set correctly

Happy movie plot generating! 🎬
