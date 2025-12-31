#!/usr/bin/env python3
"""
Generate synthetic movie plot dataset using Claude API.
Creates 100 training examples with diverse genres and keywords.
"""

import json
import random
import time
import os
from pathlib import Path
from anthropic import Anthropic

# Genre distribution for diversity
GENRE_DISTRIBUTION = {
    "Sci-Fi": 15,
    "Film Noir": 10,
    "Gothic Horror": 10,
    "Cyberpunk": 10,
    "Western": 10,
    "Psychological Thriller": 10,
    "Fantasy Epic": 10,
    "Romantic Comedy": 10,
    "Dystopian": 8,
    "Mystery": 7,
}

# Keyword pool (200+ diverse keywords)
KEYWORDS = [
    # Emotions
    "betrayal", "love", "revenge", "fear", "hope", "despair", "jealousy",
    "redemption", "guilt", "obsession", "paranoia", "loneliness", "courage",
    # Objects
    "ring", "locket", "photograph", "letter", "weapon", "key", "mirror",
    "artifact", "painting", "diary", "mask", "crown", "book", "map",
    # Actions
    "escape", "pursuit", "investigation", "heist", "rebellion", "conspiracy",
    "murder", "survival", "sacrifice", "discovery", "transformation",
    # Settings
    "rain", "desert", "city", "forest", "ocean", "mountain", "underground",
    "space station", "mansion", "laboratory", "temple", "ruins", "island",
    # Technology (for Sci-Fi/Cyberpunk)
    "artificial intelligence", "neural implant", "time travel", "cloning",
    "virtual reality", "cyberspace", "augmentation", "quantum", "hologram",
    # Supernatural (for Horror/Fantasy)
    "curse", "prophecy", "demon", "ghost", "magic", "ritual", "possession",
    "immortality", "shapeshifter", "portal", "dimension", "witch", "vampire",
    # Social
    "class divide", "corruption", "power", "identity", "memory", "truth",
    "justice", "revolution", "war", "peace", "family", "legacy", "destiny",
    # Noir specific
    "detective", "femme fatale", "double-cross", "alibi", "cigarette smoke",
    "shadowy figure", "missing person", "blackmail", "frame-up",
    # Western specific
    "outlaw", "sheriff", "frontier", "duel", "gold rush", "cattle", "saloon",
    "gunslinger", "railroad", "bounty", "homestead",
    # Romance specific
    "chance meeting", "misunderstanding", "second chance", "forbidden love",
    "rival", "wedding", "reunion", "confession",
    # Thriller specific
    "witness", "cover-up", "stalker", "countdown", "hidden identity",
    "double agent", "hostage", "trap", "evidence",
    # Mystery specific
    "clue", "suspect", "alibi", "red herring", "locked room", "inheritance",
    "disappearance", "anonymous tip", "false accusation",
    # Additional variety
    "parallel universe", "chosen one", "mentor", "ancient text", "abandoned",
    "experiment gone wrong", "last survivor", "secret society", "decoded",
    "underground network", "resistance", "simulation", "awakening", "echo",
    "shadow", "reflection", "forgotten", "buried", "revelation", "fracture",
    "asylum", "carnival", "train", "lighthouse", "clockwork", "epidemic",
    "sanctuary", "exile", "crossroads", "gamble", "debt", "promise", "oath",
    "vision", "omen", "relic", "fragment", "cipher", "signal", "frequency",
    "resonance", "void", "nexus", "convergence", "divergence", "threshold",
    "catalyst", "paradox", "loop", "cascade", "collapse", "emergence",
]


def generate_keywords(genre, num_keywords=3):
    """Generate random keywords, with some genre-specific preferences."""
    genre_specific = {
        "Sci-Fi": ["artificial intelligence", "space station", "time travel",
                   "quantum", "hologram", "cloning", "cyberspace", "parallel universe"],
        "Cyberpunk": ["neural implant", "cyberspace", "augmentation", "virtual reality",
                      "artificial intelligence", "corporation", "underground network"],
        "Film Noir": ["detective", "femme fatale", "rain", "betrayal", "cigarette smoke",
                      "double-cross", "alibi", "shadowy figure"],
        "Western": ["outlaw", "sheriff", "frontier", "duel", "saloon", "gunslinger",
                    "bounty", "desert", "railroad"],
        "Gothic Horror": ["curse", "mansion", "ghost", "prophecy", "possession",
                          "witch", "ruins", "ritual", "vampire"],
        "Romantic Comedy": ["chance meeting", "misunderstanding", "wedding", "rival",
                            "confession", "second chance", "forbidden love"],
        "Psychological Thriller": ["paranoia", "obsession", "identity", "stalker",
                                   "hidden identity", "memory", "witness"],
        "Mystery": ["clue", "suspect", "disappearance", "detective", "locked room",
                    "red herring", "investigation", "evidence"],
        "Fantasy Epic": ["prophecy", "chosen one", "magic", "quest", "ancient text",
                         "portal", "dimension", "shapeshifter", "mentor"],
        "Dystopian": ["rebellion", "surveillance", "resistance", "class divide",
                      "revolution", "corruption", "escape", "underground network"],
    }

    # Use genre-specific keywords 60% of the time, general pool 40%
    keywords_pool = KEYWORDS.copy()
    if genre in genre_specific:
        # Bias toward genre-specific keywords
        genre_pool = genre_specific[genre] * 3 + KEYWORDS
        keywords_pool = genre_pool

    selected = random.sample(keywords_pool, min(num_keywords, len(keywords_pool)))
    return selected


def generate_movie_plot(client, genre, keywords, retries=3):
    """Generate a movie plot using Claude API."""
    keywords_str = ", ".join(keywords)

    prompt = f"""Generate a creative, professional movie plot (200-300 words) for a {genre} film.

Keywords to incorporate naturally into the story: {keywords_str}

The plot should:
- Be engaging and suitable for a feature film
- Have a clear narrative arc
- Incorporate all keywords organically
- Match the {genre} genre conventions
- Be exactly 200-300 words

Output only the plot, no title, no preamble, no additional text."""

    for attempt in range(retries):
        try:
            response = client.messages.create(
                model="claude-haiku-4.5-20250929",  # Haiku 4.5 for cost efficiency
                max_tokens=500,
                messages=[{"role": "user", "content": prompt}]
            )

            plot = response.content[0].text.strip()

            # Validate word count
            word_count = len(plot.split())
            if 200 <= word_count <= 300:
                return plot
            else:
                print(f"  ⚠️  Word count {word_count} outside range, retrying...")

        except Exception as e:
            print(f"  ❌ API error (attempt {attempt + 1}/{retries}): {e}")
            if attempt < retries - 1:
                time.sleep(5 * (attempt + 1))  # Exponential backoff

    return None


def main():
    # Check for API key
    api_key = os.environ.get("ANTHROPIC_API_KEY")
    if not api_key:
        print("❌ Error: ANTHROPIC_API_KEY environment variable not set")
        print("Please set it with: export ANTHROPIC_API_KEY='your-key-here'")
        return

    client = Anthropic(api_key=api_key)

    # Prepare output paths
    data_dir = Path(__file__).parent.parent / "data"
    data_dir.mkdir(exist_ok=True)
    train_file = data_dir / "train.jsonl"
    val_file = data_dir / "validation.jsonl"

    print("🎬 MovieLLM Data Generation")
    print("=" * 60)
    print(f"Generating 100 movie plot examples...")
    print(f"Output: {train_file} (80 examples)")
    print(f"        {val_file} (20 examples)")
    print("=" * 60)

    all_examples = []
    example_count = 0

    # Generate examples by genre
    for genre, count in GENRE_DISTRIBUTION.items():
        print(f"\n📽️  Generating {count} {genre} plots...")

        for i in range(count):
            example_count += 1
            keywords = generate_keywords(genre, num_keywords=random.randint(3, 5))
            keywords_str = ", ".join(keywords)

            print(f"  [{example_count}/100] Keywords: {keywords_str}")

            plot = generate_movie_plot(client, genre, keywords)

            if plot:
                example = {
                    "prompt": f"Genre: {genre}. Keywords: {keywords_str}",
                    "target": plot
                }
                all_examples.append(example)
                word_count = len(plot.split())
                print(f"  ✅ Generated ({word_count} words)")
            else:
                print(f"  ❌ Failed after retries, skipping...")

            # Rate limiting: 5 requests per minute
            time.sleep(12)  # 12 seconds = 5 req/min

    # Shuffle for better distribution
    random.shuffle(all_examples)

    # Split into train (80) and validation (20)
    train_examples = all_examples[:80]
    val_examples = all_examples[80:]

    # Save to JSONL files
    print("\n💾 Saving datasets...")

    with open(train_file, 'w') as f:
        for example in train_examples:
            f.write(json.dumps(example) + '\n')
    print(f"✅ Saved {len(train_examples)} training examples to {train_file}")

    with open(val_file, 'w') as f:
        for example in val_examples:
            f.write(json.dumps(example) + '\n')
    print(f"✅ Saved {len(val_examples)} validation examples to {val_file}")

    print("\n" + "=" * 60)
    print("🎉 Data generation complete!")
    print(f"Total examples: {len(all_examples)}")
    print(f"Training: {len(train_examples)} | Validation: {len(val_examples)}")
    print("=" * 60)

    # Sample preview
    print("\n📖 Sample example:")
    sample = random.choice(train_examples)
    print(f"Prompt: {sample['prompt']}")
    print(f"Target: {sample['target'][:150]}...")


if __name__ == "__main__":
    main()
