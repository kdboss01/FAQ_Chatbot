# nlp_engine.py

import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from nltk.stem import WordNetLemmatizer
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import string

from faq_data import FAQ_DATA

# --- Setup ---
lemmatizer = WordNetLemmatizer()
stop_words = set(stopwords.words('english'))
stop_words.update(["much", "many", "get", "make", "use", "need", "want", "know", "tell", "give"])

# --- Step 1: Text Preprocessing Function ---
def preprocess(text):
    """
    Cleans and normalizes a text string.
    Steps: lowercase → tokenize → remove punctuation → remove stopwords → lemmatize
    """
    # Lowercase
    text = text.lower()

    # Tokenize into individual words
    tokens = word_tokenize(text)

    # Remove punctuation and stopwords, then lemmatize
    cleaned = [
        lemmatizer.lemmatize(token)
        for token in tokens
        if token not in string.punctuation and token not in stop_words
    ]

    return " ".join(cleaned)


# --- Step 2: Preprocess all FAQ questions at startup ---
faq_questions_raw = [faq["question"] for faq in FAQ_DATA]
faq_answers = [faq["answer"] for faq in FAQ_DATA]

faq_questions_processed = [preprocess(q) for q in faq_questions_raw]


# --- Step 3: Build TF-IDF Matrix from FAQ Questions ---
vectorizer = TfidfVectorizer()
tfidf_matrix = vectorizer.fit_transform(faq_questions_processed)


# --- Step 4: Match User Query to Best FAQ ---
def get_best_answer(user_query, threshold=0.1):
    """
    Takes a user's question, preprocesses it, and finds the closest FAQ.
    Returns the best matching answer or a fallback message.

    Parameters:
        user_query (str): The question typed by the user.
        threshold (float): Minimum similarity score to consider a match valid.

    Returns:
        dict: {
            "answer": str,
            "matched_question": str,
            "score": float
        }
    """
    # Preprocess the user's input
    processed_query = preprocess(user_query)

    # Transform user query using the SAME vectorizer (do not re-fit!)
    query_vector = vectorizer.transform([processed_query])

    # Compute cosine similarity between user query and all FAQ questions
    similarities = cosine_similarity(query_vector, tfidf_matrix).flatten()

    # Find the index of the highest similarity score
    best_idx = similarities.argmax()
    best_score = similarities[best_idx]

    # If score is above threshold, return the matched answer
    if best_score >= threshold:
        return {
            "answer": faq_answers[best_idx],
            "matched_question": faq_questions_raw[best_idx],
            "score": round(float(best_score), 4)
        }
    else:
        return {
            "answer": "Sorry, I couldn't find a relevant answer. Please try rephrasing your question.",
            "matched_question": None,
            "score": 0.0
        }