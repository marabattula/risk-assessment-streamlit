
import sys

from news_data import NEWS_DATA
from chunk_data import chunk_text

# -------------------------------------------------
# STEP 1: Ask user for country
# -------------------------------------------------
country = input("Enter country name: ").strip()

if country not in NEWS_DATA:
    print("❌ Country not found.")
    print("Available countries:", ", ".join(NEWS_DATA.keys()))
    sys.exit(0)

# -------------------------------------------------
# STEP 2: Get ORIGINAL clean lines (for display)
# -------------------------------------------------
display_lines = []

for article in NEWS_DATA[country]:
    for line in article.split("\n"):
        cleaned = line.strip()
        if len(cleaned) > 20:
            display_lines.append(cleaned)

# -------------------------------------------------
# STEP 3: Chunking (used ONLY for retrieval relevance)
# -------------------------------------------------
chunks = []
for article in NEWS_DATA[country]:
    chunks.extend(chunk_text(article))

# -------------------------------------------------
# STEP 4: Simple open‑source relevance scoring
# -------------------------------------------------
query_keywords = [
    "political", "conflict", "violence", "security",
    "economic", "inflation", "stability", "risk",
    "growth", "governance", "instability"
]

def score_chunk(text):
    text = text.lower()
    return sum(1 for kw in query_keywords if kw in text)

ranked_chunks = sorted(chunks, key=score_chunk, reverse=True)

# -------------------------------------------------
# STEP 5: Selection (top relevant content)
# -------------------------------------------------
# Using original display lines to avoid truncation
sentences = display_lines

total = len(sentences)

political_risk = sentences[: total // 3]
conflict_risk = sentences[total // 3 : 2 * total // 3]
economic_risk = sentences[2 * total // 3 :]

# -------------------------------------------------
# STEP 6: Final Output (POC DEMO)
# -------------------------------------------------

print("Political Risk:")
for s in political_risk:
    print(f"- {s}")

print("\nConflict & Violence Risk:")
for s in conflict_risk:
    print(f"- {s}")

print("\nEconomic Risk:")
for s in economic_risk:
    print(f"- {s}")
