from collections import Counter
import re


def analyze_text(text):
    words = re.findall(r"\b[\w'-]+\b", text)
    sentences = re.findall(r"[.!?]+", text)

    word_count = len(words)
    character_count = len(text)
    sentence_count = len(sentences)

    word_frequency = Counter(word.lower() for word in words)

    return {
        "words": word_count,
        "characters": character_count,
        "sentences": sentence_count,
        "top_words": word_frequency.most_common(5),
    }


def main():
    print("=" * 45)
    print("          AI TEXT ANALYZER")
    print("=" * 45)

    text = input("\nEnter text: ").strip()

    if not text:
        print("❌ Text cannot be empty.")
        return

    result = analyze_text(text)

    print("\n" + "=" * 45)
    print("             TEXT ANALYSIS")
    print("=" * 45)
    print(f"Words       : {result['words']}")
    print(f"Characters  : {result['characters']}")
    print(f"Sentences   : {result['sentences']}")

    print("\nTop 5 words:")
    for word, count in result["top_words"]:
        print(f"  {word}: {count}")

    print("=" * 45)


if __name__ == "__main__":
    main()