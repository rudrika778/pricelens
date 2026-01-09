def detect_shrinkflation(text: str) -> bool:
    keywords = ["same price", "reduced", "less quantity", "smaller pack"]
    return any(word in text.lower() for word in keywords)
