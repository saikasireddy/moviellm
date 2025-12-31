#!/usr/bin/env python3
"""
Merge LoRA adapter weights with base Llama 3.1 8B model.
This creates a standalone model for GGUF conversion and Ollama deployment.
"""

import argparse
import torch
from pathlib import Path
from transformers import AutoModelForCausalLM, AutoTokenizer
from peft import PeftModel


def merge_lora_weights(
    base_model_name="meta-llama/Llama-3.1-8B-Instruct",
    adapter_path="./outputs/moviellm",
    output_path="./merged_model",
    torch_dtype=torch.float16
):
    """
    Merge LoRA adapter weights with base model.

    Args:
        base_model_name: HuggingFace model ID for base model
        adapter_path: Path to LoRA adapter weights
        output_path: Where to save merged model
        torch_dtype: Data type for model weights (float16 or bfloat16)
    """

    print("=" * 70)
    print("MovieLLM - LoRA Merge Script")
    print("=" * 70)

    # Load base model
    print(f"\n📥 Loading base model: {base_model_name}")
    print("This may take a few minutes...")

    base_model = AutoModelForCausalLM.from_pretrained(
        base_model_name,
        torch_dtype=torch_dtype,
        device_map='auto',
        trust_remote_code=True
    )

    print(f"✅ Base model loaded")

    # Load LoRA adapter
    print(f"\n📥 Loading LoRA adapter from: {adapter_path}")

    model = PeftModel.from_pretrained(base_model, adapter_path)

    print("✅ LoRA adapter loaded")

    # Merge weights
    print("\n🔄 Merging LoRA weights with base model...")
    print("This process combines the adapter with the base model.")

    merged_model = model.merge_and_unload()

    print("✅ Weights merged successfully")

    # Save merged model
    output_path = Path(output_path)
    output_path.mkdir(parents=True, exist_ok=True)

    print(f"\n💾 Saving merged model to: {output_path}")

    merged_model.save_pretrained(output_path)

    # Save tokenizer
    print("💾 Saving tokenizer...")
    tokenizer = AutoTokenizer.from_pretrained(base_model_name)
    tokenizer.save_pretrained(output_path)

    print("✅ Tokenizer saved")

    print("\n" + "=" * 70)
    print("✅ Merge complete!")
    print("=" * 70)
    print(f"\nMerged model saved to: {output_path}")
    print("\nNext steps:")
    print("1. Convert to GGUF format using llama.cpp:")
    print(f"   python llama.cpp/convert_hf_to_gguf.py {output_path} \\")
    print("       --outfile moviellm-f16.gguf --outtype f16")
    print("\n2. Quantize the GGUF model:")
    print("   ./llama.cpp/llama-quantize moviellm-f16.gguf \\")
    print("       moviellm-q4_k_m.gguf Q4_K_M")
    print("\n3. Import to Ollama:")
    print("   ollama create moviellm -f deployment/Modelfile")
    print("=" * 70)


def main():
    parser = argparse.ArgumentParser(
        description="Merge LoRA adapter with base Llama 3.1 8B model"
    )
    parser.add_argument(
        "--base-model",
        type=str,
        default="meta-llama/Llama-3.1-8B-Instruct",
        help="HuggingFace model ID for base model"
    )
    parser.add_argument(
        "--adapter-path",
        type=str,
        default="./outputs/moviellm",
        help="Path to LoRA adapter weights"
    )
    parser.add_argument(
        "--output-path",
        type=str,
        default="./merged_model",
        help="Where to save merged model"
    )
    parser.add_argument(
        "--dtype",
        type=str,
        choices=["float16", "bfloat16"],
        default="float16",
        help="Data type for model weights"
    )

    args = parser.parse_args()

    dtype = torch.float16 if args.dtype == "float16" else torch.bfloat16

    merge_lora_weights(
        base_model_name=args.base_model,
        adapter_path=args.adapter_path,
        output_path=args.output_path,
        torch_dtype=dtype
    )


if __name__ == "__main__":
    main()
