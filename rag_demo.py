
# ==================================
# FINAL CLEAN RAG DEMO (HR POLICIES)
# ==================================

# STEP 1: Load data
with open("data.txt", "r") as f:
    text = f.read()

# STEP 2: Chunk by policy blocks
chunks = []
current_chunk = []

for line in text.splitlines():
    if line.strip().endswith("POLICY:"):
        if current_chunk:
            chunks.append("\n".join(current_chunk))
            current_chunk = []
    current_chunk.append(line)

# add last chunk
if current_chunk:
    chunks.append("\n".join(current_chunk))

print("Number of chunks:", len(chunks))

# STEP 3: Ask question
question = input("\nAsk a question: ").lower()

# STEP 4: Keyword cleanup
stop_words = {
    "the", "is", "are", "of", "in", "and", "to",
    "for", "with", "on", "a", "an", "what", "does"
}

question_words = [
    w for w in question.split()
    if w not in stop_words
]

# STEP 5: Find best matching policy
best_chunk = None
best_score = 0

for chunk in chunks:
    score = 0
    chunk_lower = chunk.lower()

    for word in question_words:
        if word in chunk_lower:
            score += 1

    if score > best_score:
        best_score = score
        best_chunk = chunk

# STEP 6: Show answer
print("\nAnswer:\n")

if best_chunk:
    print(best_chunk.strip())
else:
    print("Sorry, not found in data.")
