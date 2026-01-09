def calculate_unit_price_change(text: str):
    if "per kg" in text.lower() or "per liter" in text.lower():
        return "Unit price comparison suggests increased cost per unit."
    return None
