# Import the HuggingFace transformers pipeline to do NER (Named Entity Recognition)
from transformers import pipeline

# Import defaultdict to automatically create empty lists for new keys in a dictionary
from collections import defaultdict

# Create and initialize the NER model once (so it doesn't reload every time we call the function)
# The option grouped_entities=True groups related tokens into one entity (example: "New York")
ner_pipeline = pipeline("ner", grouped_entities=True)


# This function extracts named entities from the input text
# It only keeps entities with confidence score >= min_score (default is 0.5)
def get_entities(text, min_score=0.5):
    # Run the NER model on the input text, and get a list of entities found
    results = ner_pipeline(text)

    # Create a dictionary to group entities by their label (example, PER, LOC)
    grouped = defaultdict(list)

    # Loop through each detected entity
    for entity in results:
        # Get the confidence score of the prediction and round to 2 decimal places
        score = round(entity["score"], 2)

        # Skip this entity if the score is less than the minimum threshold
        if score < min_score:
            continue

        # Remove any "##" characters from the entity word (used in tokenization)
        word = entity["word"].replace("##", "")

        # Add the word and its score to the corresponding entity group (PER, LOC, etc..)
        grouped[entity["entity_group"]].append((word, score))

    # Create a list to hold nicely formatted output lines
    output_lines = []

    # Sort entity groups alphabetically and format them one by one
    for label in sorted(grouped.keys()):
        output_lines.append(f"\n{label}:")  # Add the entity label (like "PER:")

        # For each word in this group, format it with its score as a percentage
        for word, score in grouped[label]:
            percent = f"{int(score * 100)}%"  # Convert float score of prediction to percentage string to display in template
            output_lines.append(f"  - {word} ({percent})")  # Format each entry

    # Join all the formatted lines into a single string separated by newlines
    return "\n".join(output_lines)
