import re

POSITIVE_WORDS = {"хороший", "хорошо", "отлично", "понравилось", "спасибо", "супер", "быстро"}
NEGATIVE_WORDS = {"плохой", "плохо", "ужасно", "ужасный", "разочарован", "дорого", "медленно"}


def classify(text: str) -> str:
    words = re.findall(r"[а-яё]+", text.lower())
    positive = sum(word in POSITIVE_WORDS for word in words)
    negative = sum(word in NEGATIVE_WORDS for word in words)
    return "negative" if negative > positive else "positive"
