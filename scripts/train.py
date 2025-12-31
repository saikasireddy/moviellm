#!/usr/bin/env python3
"""
Fine-tuning script for language models.
Supports full fine-tuning and parameter-efficient fine-tuning (LoRA).
"""

import argparse
import yaml
import json
from pathlib import Path
from transformers import (
    AutoModelForCausalLM,
    AutoTokenizer,
    TrainingArguments,
    Trainer,
    DataCollatorForLanguageModeling,
    BitsAndBytesConfig,
    EarlyStoppingCallback
)
from datasets import load_dataset
from peft import LoraConfig, get_peft_model, TaskType
import torch


def load_config(config_path):
    """Load configuration from YAML file."""
    with open(config_path, 'r') as f:
        return yaml.safe_load(f)


def prepare_dataset(tokenizer, train_file, val_file, max_length):
    """Load and tokenize dataset for instruction tuning."""

    def format_instruction(example):
        """Format prompt+target into Llama 3.1 chat template."""
        messages = [
            {"role": "system", "content": "You are a creative movie plot writer."},
            {"role": "user", "content": example["prompt"]},
            {"role": "assistant", "content": example["target"]}
        ]
        # Use Llama 3.1's built-in chat template
        text = tokenizer.apply_chat_template(
            messages,
            tokenize=False,
            add_generation_prompt=False
        )
        return {"text": text}

    def tokenize_function(examples):
        # Tokenize the formatted text
        model_inputs = tokenizer(
            examples["text"],
            truncation=True,
            max_length=max_length,
            padding="max_length"
        )
        # Copy input_ids to labels for causal LM
        model_inputs["labels"] = model_inputs["input_ids"].copy()
        return model_inputs

    # Load datasets
    train_data = load_dataset('json', data_files=train_file, split='train')
    train_data = train_data.map(format_instruction, remove_columns=["prompt", "target"])
    train_data = train_data.map(tokenize_function, batched=True)

    if val_file and Path(val_file).exists():
        val_data = load_dataset('json', data_files=val_file, split='train')
        val_data = val_data.map(format_instruction, remove_columns=["prompt", "target"])
        val_data = val_data.map(tokenize_function, batched=True)
    else:
        val_data = None

    return train_data, val_data


def main():
    parser = argparse.ArgumentParser(description='Fine-tune a language model')
    parser.add_argument('--config', type=str, required=True,
                       help='Path to config YAML file')
    args = parser.parse_args()
    
    # Load configuration
    config = load_config(args.config)
    model_config = config['model']
    training_config = config['training']
    data_config = config['data']
    
    # Load tokenizer and model
    print(f"Loading model: {model_config['name']}")
    tokenizer = AutoTokenizer.from_pretrained(model_config['name'])
    if tokenizer.pad_token is None:
        tokenizer.pad_token = tokenizer.eos_token

    # Configure 4-bit quantization for memory efficiency
    bnb_config = BitsAndBytesConfig(
        load_in_4bit=True,
        bnb_4bit_use_double_quant=True,
        bnb_4bit_quant_type="nf4",
        bnb_4bit_compute_dtype=torch.bfloat16 if training_config.get('bf16') else torch.float16
    )

    model = AutoModelForCausalLM.from_pretrained(
        model_config['name'],
        quantization_config=bnb_config,
        device_map='auto',
        trust_remote_code=True
    )
    
    # Apply PEFT if enabled
    if model_config.get('use_peft', False):
        print("Applying LoRA configuration...")
        peft_config_dict = model_config['peft_config']
        peft_config = LoraConfig(
            task_type=TaskType.CAUSAL_LM,
            r=peft_config_dict['r'],
            lora_alpha=peft_config_dict['lora_alpha'],
            target_modules=peft_config_dict['target_modules'],
            lora_dropout=peft_config_dict['lora_dropout'],
        )
        model = get_peft_model(model, peft_config)
        model.print_trainable_parameters()
    
    # Prepare dataset
    print("Loading and tokenizing dataset...")
    train_dataset, val_dataset = prepare_dataset(
        tokenizer,
        data_config['train_file'],
        data_config.get('validation_file'),
        data_config['max_seq_length']
    )
    
    # Data collator
    data_collator = DataCollatorForLanguageModeling(
        tokenizer=tokenizer,
        mlm=False  # Set to True for masked language modeling
    )
    
    # Training arguments
    training_args = TrainingArguments(
        output_dir=training_config['output_dir'],
        num_train_epochs=training_config['num_train_epochs'],
        per_device_train_batch_size=training_config['per_device_train_batch_size'],
        per_device_eval_batch_size=training_config.get('per_device_eval_batch_size', 4),
        gradient_accumulation_steps=training_config['gradient_accumulation_steps'],
        learning_rate=training_config['learning_rate'],
        warmup_steps=training_config['warmup_steps'],
        logging_steps=training_config['logging_steps'],
        save_steps=training_config['save_steps'],
        eval_steps=training_config.get('eval_steps', 500),
        save_total_limit=training_config.get('save_total_limit', 3),
        fp16=training_config.get('fp16', False),
        bf16=training_config.get('bf16', False),
        evaluation_strategy='steps' if val_dataset else 'no',
        save_strategy='steps',
        load_best_model_at_end=True if val_dataset else False,
    )
    
    # Early stopping callback to prevent overfitting
    early_stopping_callback = EarlyStoppingCallback(
        early_stopping_patience=3,
        early_stopping_threshold=0.01
    )

    # Initialize trainer
    trainer = Trainer(
        model=model,
        args=training_args,
        train_dataset=train_dataset,
        eval_dataset=val_dataset,
        data_collator=data_collator,
        callbacks=[early_stopping_callback] if val_dataset else None
    )
    
    # Train
    print("Starting training...")
    trainer.train()
    
    # Save final model
    print("Saving final model...")
    trainer.save_model()
    tokenizer.save_pretrained(training_config['output_dir'])
    
    print("Training complete!")


if __name__ == '__main__':
    main()

