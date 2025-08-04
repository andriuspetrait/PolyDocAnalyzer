import re
from collections import Counter

def clean_text(text):
    return re.sub(r"[^a-zA-Z0-9\s]", "", text).lower()

def word_frequency(text, top_n=10):
    words = clean_text(text).split()
    return Counter(words).most_common(top_n)

def sentence_count(text):
    return len(re.findall(r"[.!?]", text))

def summary(text, num_sentences=3):
    sentences = re.split(r'(?<=[.!?]) +', text)
    return " ".join(sentences[:num_sentences])