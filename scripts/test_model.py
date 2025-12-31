#!/usr/bin/env python3
"""
Test the MovieLLM model via Ollama.
Validates that the model generates plots that match the requirements.
"""

import subprocess
import json
import time


# Test prompts covering different genres
TEST_PROMPTS = [
    "Genre: Film Noir. Keywords: detective, femme fatale, corruption",
    "Genre: Sci-Fi. Keywords: time travel, paradox, alternate timeline",
    "Genre: Gothic Horror. Keywords: haunted mansion, family curse, supernatural",
    "Genre: Western. Keywords: outlaw, duel, frontier justice",
    "Genre: Cyberpunk. Keywords: neural implant, corporate espionage, hacker",
    "Genre: Romantic Comedy. Keywords: chance meeting, misunderstanding, wedding",
    "Genre: Psychological Thriller. Keywords: paranoia, identity, memory manipulation",
    "Genre: Fantasy Epic. Keywords: prophecy, quest, ancient magic",
    "Genre: Dystopian. Keywords: rebellion, surveillance, resistance",
    "Genre: Mystery. Keywords: locked room, clue, red herring",
]


def test_ollama_model(model_name="moviellm"):
    """
    Test the MovieLLM model via Ollama CLI.

    Args:
        model_name: Name of the Ollama model to test
    """

    print("=" * 80)
    print(f"🎬 Testing MovieLLM Model: {model_name}")
    print("=" * 80)

    # Check if Ollama is installed
    try:
        subprocess.run(["ollama", "list"], capture_output=True, check=True)
    except (subprocess.CalledProcessError, FileNotFoundError):
        print("❌ Error: Ollama is not installed or not in PATH")
        print("Install with: brew install ollama")
        return

    # Check if model exists
    result = subprocess.run(
        ["ollama", "list"],
        capture_output=True,
        text=True
    )

    if model_name not in result.stdout:
        print(f"❌ Error: Model '{model_name}' not found in Ollama")
        print("\nAvailable models:")
        print(result.stdout)
        print(f"\nCreate the model with:")
        print(f"  ollama create {model_name} -f deployment/Modelfile")
        return

    print(f"✅ Model '{model_name}' found\n")

    results = []

    for i, prompt in enumerate(TEST_PROMPTS, 1):
        print(f"\n{'=' * 80}")
        print(f"Test {i}/{len(TEST_PROMPTS)}")
        print(f"{'=' * 80}")
        print(f"📝 Prompt: {prompt}")

        try:
            # Run Ollama with the prompt
            result = subprocess.run(
                ["ollama", "run", model_name, prompt],
                capture_output=True,
                text=True,
                timeout=30
            )

            if result.returncode != 0:
                print(f"❌ Error running model: {result.stderr}")
                continue

            plot = result.stdout.strip()

            # Validate output
            word_count = len(plot.split())
            genre = prompt.split("Keywords:")[0].replace("Genre:", "").strip()
            keywords = [k.strip() for k in prompt.split("Keywords:")[1].split(",")]

            # Check word count
            word_count_ok = 200 <= word_count <= 350  # Allow some flexibility

            # Check if keywords appear in plot (case-insensitive)
            plot_lower = plot.lower()
            keywords_found = [kw for kw in keywords if kw.lower() in plot_lower]
            keyword_coverage = len(keywords_found) / len(keywords)

            # Print results
            print(f"\n📖 Generated Plot:")
            print("-" * 80)
            print(plot)
            print("-" * 80)

            print(f"\n📊 Validation:")
            print(f"  Word count: {word_count} {'✅' if word_count_ok else '⚠️ (expected 200-300)'}")
            print(f"  Keywords found: {len(keywords_found)}/{len(keywords)} {'✅' if keyword_coverage >= 0.5 else '⚠️'}")
            if len(keywords_found) < len(keywords):
                missing = [kw for kw in keywords if kw not in keywords_found]
                print(f"  Missing keywords: {', '.join(missing)}")

            results.append({
                "prompt": prompt,
                "plot": plot,
                "word_count": word_count,
                "word_count_ok": word_count_ok,
                "keywords_found": len(keywords_found),
                "keywords_total": len(keywords),
                "keyword_coverage": keyword_coverage,
            })

            # Small delay between requests
            time.sleep(1)

        except subprocess.TimeoutExpired:
            print("❌ Request timed out (>30 seconds)")
        except Exception as e:
            print(f"❌ Error: {e}")

    # Summary
    print(f"\n\n{'=' * 80}")
    print("📊 Test Summary")
    print("=" * 80)

    if not results:
        print("No successful tests")
        return

    total_tests = len(results)
    word_count_pass = sum(1 for r in results if r["word_count_ok"])
    keyword_pass = sum(1 for r in results if r["keyword_coverage"] >= 0.5)
    avg_word_count = sum(r["word_count"] for r in results) / total_tests
    avg_keyword_coverage = sum(r["keyword_coverage"] for r in results) / total_tests

    print(f"Total tests: {total_tests}")
    print(f"Word count (200-350): {word_count_pass}/{total_tests} ({word_count_pass/total_tests*100:.1f}%)")
    print(f"Keyword coverage (≥50%): {keyword_pass}/{total_tests} ({keyword_pass/total_tests*100:.1f}%)")
    print(f"Average word count: {avg_word_count:.1f}")
    print(f"Average keyword coverage: {avg_keyword_coverage*100:.1f}%")

    # Overall assessment
    print(f"\n{'=' * 80}")
    if word_count_pass >= total_tests * 0.8 and keyword_pass >= total_tests * 0.7:
        print("✅ Overall: PASS - Model is performing well!")
    elif word_count_pass >= total_tests * 0.6 and keyword_pass >= total_tests * 0.5:
        print("⚠️  Overall: MARGINAL - Model needs improvement")
    else:
        print("❌ Overall: FAIL - Model needs retraining or parameter tuning")

    print("=" * 80)


def main():
    import argparse

    parser = argparse.ArgumentParser(description="Test MovieLLM model via Ollama")
    parser.add_argument(
        "--model",
        type=str,
        default="moviellm",
        help="Name of the Ollama model to test"
    )

    args = parser.parse_args()

    test_ollama_model(args.model)


if __name__ == "__main__":
    main()
