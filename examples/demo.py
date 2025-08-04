import sys
from polydoc import parser, analyzer

def detect_and_parse(file_path):
    if file_path.endswith('.pdf'):
        return parser.parse_pdf(file_path)
    elif file_path.endswith('.docx'):
        return parser.parse_docx(file_path)
    elif file_path.endswith('.md'):
        return parser.parse_md(file_path)
    else:
        return parser.parse_txt(file_path)

if __name__ == "__main__":
    file_path = sys.argv[1]
    raw_text = detect_and_parse(file_path)
    print("--- Summary ---")
    print(analyzer.summary(raw_text))
    print("\n--- Word Frequency ---")
    for word, freq in analyzer.word_frequency(raw_text):
        print(f"{word}: {freq}")
    print(f"\nSentence Count: {analyzer.sentence_count(raw_text)}")