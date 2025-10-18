# Import tools for breaking text into sentences and words
from nltk.tokenize import sent_tokenize, word_tokenize

# Import list of common stop words like "the", "is", "and"
from nltk.corpus import stopwords

# Import string punctuation (like .,!?)
import string


# Function to summarize text by selecting the most important sentences
def summarize_text(text, num_sentences=3):
    # If the input text is empty or only whitespace, return an empty string
    if not text.strip():
        return ""

    # Split the text into individual sentences
    sentences = sent_tokenize(text)

    # If the text has fewer sentences than requested, return the original text
    if len(sentences) <= num_sentences:
        return text

    # Get a set of common English stop words
    stop_words = set(stopwords.words("english"))

    # Dictionary to count how often each word appears (ignoring stop words and punctuation)
    word_frequencies = {}

    # Loop through each sentence
    for sentence in sentences:
        # Convert the sentence to lowercase and split it into words
        words = word_tokenize(sentence.lower())
        for word in words:
            # Skip stop words and punctuation
            if word not in stop_words and word not in string.punctuation:
                # Count each word's frequency
                word_frequencies[word] = word_frequencies.get(word, 0) + 1

    # Dictionary to score each sentence based on important words
    sentence_scores = {}

    for sentence in sentences:
        for word in word_tokenize(sentence.lower()):
            if word in word_frequencies:
                # Add the score for each important word in the sentence
                sentence_scores[sentence] = (
                    sentence_scores.get(sentence, 0) + word_frequencies[word]
                )

    # Sort sentences by their score (most important first) and take the top ones
    summarized_sentences = sorted(
        sentence_scores, key=sentence_scores.get, reverse=True
    )[:num_sentences]

    # Combine the selected top sentences into a summary
    summary = " ".join(summarized_sentences)
    return summary
