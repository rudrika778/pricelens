def effective_price_change(text: str):
    if "discount" in text.lower() and "mrp increased" in text.lower():
        return "Effective price increased despite discount."
    return None
