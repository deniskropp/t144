# demo_pipeline.py
# Description: A Python implementation of the linguistic transform pipeline,
# structured according to the Task-Agnostic Steps (TAS).

import json

# --- TAS: Declare External Dependencies ---
# We are not importing external libraries for NLP to keep this demo simple,
# but in a real-world scenario, this is where you would import libraries like
# NLTK, spaCy, or Hugging Face Transformers.

# --- Helper Functions (Dummy Implementations) ---

def tokenize(text):
    """Splits text into words."""
    return text.lower().split()

def lower(token):
    """Converts a token to lowercase."""
    return token.lower()

def lemmatize(tokens):
    """Dummy lemmatizer."""
    # In a real implementation, this would reduce words to their base form.
    return [t for t in tokens]

def is_stopword(token):
    """Dummy stopword checker."""
    return token in ["a", "the", "is", "in"]

def ner(tokens):
    """Dummy Named Entity Recognizer."""
    # Returns a list of (token, entity_type) tuples.
    entities = []
    if "alice" in tokens:
        entities.append(("alice", "PERSON"))
    if "acme" in tokens:
        entities.append(("acme", "ORGANIZATION"))
    return entities

def extract_sentiment_phrases(text):
    """Dummy sentiment phrase extractor."""
    return [text]

def unique(items):
    """Returns a list of unique items."""
    return list(set(items))

# --- TAS: Ingest Heterogeneous Sources ---
def read_source(file_path):
    """Reads data from a source file."""
    try:
        with open(file_path, 'r') as f:
            return f.read()
    except FileNotFoundError:
        return "Alice went to the Acme Corp. headquarters." # Default content

# --- TAS: Define Reusable Transformation Unit & Specify Input-Output Contract ---

# Transform 1: Text Normalization
def normalize_text(input_string: str) -> list:
    """
    Input: string
    Output: list<string>
    """
    tokens = tokenize(input_string)
    lowercased = [lower(t) for t in tokens]
    lemmas = lemmatize(lowercased)
    filtered = [t for t in lemmas if not is_stopword(t)]
    return filtered

# Transform 2: Named Entity Recognition
def extract_entities(input_string: str) -> list:
    """
    Input: string
    Output: list<entity>
    """
    tokens = tokenize(input_string)
    tagged = ner(tokens)
    return [e for e in tagged if e[1] in ["PERSON", "ORGANIZATION"]]

# Transform 3: Sentiment-Aware Lemmatization
def sentiment_lemmatizer(input_string: str) -> list:
    """
    Input: string
    Output: list<lemma>
    """
    phrases = extract_sentiment_phrases(input_string)
    lemmas = []
    for phrase in phrases:
        tokens = tokenize(phrase)
        lemmas.extend(lemmatize(tokens))
    return unique(lemmas)

# --- TAS: Compose Multiple Transformations ---
def analysis_pipeline(input_string: str) -> dict:
    """
    Composes multiple transformations into a single pipeline.
    """
    norm_text = normalize_text(input_string)
    ents = extract_entities(input_string)
    sentiment_lemmas = sentiment_lemmatizer(input_string)

    return {
        "normalized": norm_text,
        "entities": ents,
        "sentiment_lemmas": sentiment_lemmas,
    }

# --- TAS: Persist Transformation Results ---
def write_results(data, file_path):
    """Writes the output of a transformation to a file."""
    with open(file_path, 'w') as f:
        json.dump(data, f, indent=2)

# --- Main Execution ---
if __name__ == "__main__":
    
    # TAS: Ingest Heterogeneous Sources
    corpus = read_source("input.txt") # input.txt doesn't exist, will use default.

    # TAS: Apply Transformation to Data Source
    # Apply a single transformation
    normalized = normalize_text(corpus)
    
    # TAS: Persist Transformation Results
    write_results(normalized, "py_normalized_output.json")
    print("Normalized output written to py_normalized_output.json")

    # Apply the composite pipeline
    analysis_results = analysis_pipeline(corpus)
    write_results(analysis_results, "py_analysis_output.json")
    print("Analysis pipeline output written to py_analysis_output.json")

