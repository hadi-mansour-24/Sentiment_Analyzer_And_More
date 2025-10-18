# Import the VADER sentiment analyzer from NLTK
from nltk.sentiment.vader import SentimentIntensityAnalyzer
import nltk

# Download the VADER lexicon, which contains a list of words and their sentiment scores
nltk.download("vader_lexicon")


# This function takes a piece of text and returns its sentiment (Positive, Negative, or Neutral)
def analyze_sentiment(text):
    # Create an instance of the sentiment analyzer
    sia = SentimentIntensityAnalyzer()

    # Use the analyzer to get a dictionary of sentiment scores
    # It includes 'neg' (negative), 'neu' (neutral), 'pos' (positive), and 'compound' (overall score)
    scores = sia.polarity_scores(text)

    # The 'compound' score is the most important. It summarizes the sentiment:
    # It ranges from -1 (most negative) to +1 (most positive)
    compound = scores["compound"]

    # Use thresholds to classify the sentiment based on the compound score
    if compound >= 0.1:
        return "Positive"  # If the score is moderately positive
    elif compound <= -0.1:
        return "Negative"  # If the score is moderately negative
    else:
        return "Neutral"  # If the score is close to zero
