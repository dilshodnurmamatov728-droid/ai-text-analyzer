import os
from collections import Counter
import re

from dotenv import load_dotenv
from openai import OpenAI
from textblob import TextBlob


# .env faylidagi API keyni yuklash
load_dotenv(override=True)

api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    raise ValueError("OPENAI_API_KEY topilmadi. .env faylini tekshiring.")

client = OpenAI(api_key=api_key)


def analyze_text(text):
    words = re.findall(r"\b[\w'-]+\b", text)
    sentences = re.findall(r"[.!?]+", text)

    word_count = len(words)
    character_count = len(text)
    sentence_count = len(sentences)

    word_frequency = Counter(word.lower() for word in words)

    blob = TextBlob(text)
    sentiment = blob.sentiment

    return {
        "words": word_count,
        "characters": character_count,
        "sentences": sentence_count,
        "top_words": word_frequency.most_common(5),
        "polarity": sentiment.polarity,
        "subjectivity": sentiment.subjectivity,
    }


def ai_analyze(text):
    response = client.responses.create(
        model="gpt-5-mini",
        instructions=(
            "You are an AI text analyzer. "
            "Analyze the user's text and provide a concise analysis. "
            "Include: sentiment, main topic, writing style, "
            "and two useful suggestions for improvement."
        ),
        input=text,
    )

    return response.output_text


def get_sentiment_label(polarity):
    if polarity > 0.1:
        return "Positive"
    elif polarity < -0.1:
        return "Negative"
    else:
        return "Neutral"


def get_sentiment_description(polarity):
    if polarity > 0.1:
        return "The text has a positive tone."
    elif polarity < -0.1:
        return "The text has a negative tone."
    else:
        return "The text has a neutral tone."


def main():
    print("=" * 50)
    print("             AI TEXT ANALYZER")
    print("=" * 50)

    text = input("\nEnter text: ").strip()

    if not text:
        print("❌ Text cannot be empty.")
        return

    # Oddiy statistik tahlil
    result = analyze_text(text)

    sentiment_label = get_sentiment_label(result["polarity"])
    sentiment_description = get_sentiment_description(result["polarity"])

    print("\n" + "=" * 50)
    print("              TEXT ANALYSIS")
    print("=" * 50)

    print(f"Words       : {result['words']}")
    print(f"Characters  : {result['characters']}")
    print(f"Sentences   : {result['sentences']}")
    print(f"Polarity    : {result['polarity']:.2f}")
    print(f"Sentiment   : {sentiment_label}")
    print(f"Description : {sentiment_description}")
    print(f"Subjectivity: {result['subjectivity']:.2f}")

    print("\nTop 5 words:")
    for word, count in result["top_words"]:
        print(f"  {word}: {count}")

    # AI tahlili
    print("\n" + "=" * 50)
    print("                AI ANALYSIS")
    print("=" * 50)

    try:
        ai_result = ai_analyze(text)
        print(ai_result)
    except Exception:
        print("AI analysis is currently unavailable.")

    print("=" * 50)


if __name__ == "__main__":
    main()
