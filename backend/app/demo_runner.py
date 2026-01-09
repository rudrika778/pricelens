import os
import csv
from .logic.ai_explainer import explain_price_change, extract_text_from_image

# --- Shrinkflation calculation ---
def shrinkflation_score(old_price, new_price, old_qty, new_qty):
    """
    Calculate shrinkflation score: 
    score > 1 means price increase per unit, <1 means decrease
    """
    try:
        old_price = float(old_price)
        new_price = float(new_price)
        # Remove units if present
        old_qty = float(str(old_qty).replace('g','').replace('ml',''))
        new_qty = float(str(new_qty).replace('g','').replace('ml',''))
        if new_qty == 0 or old_price == 0:
            return None
        score = (new_price / old_price) * (old_qty / new_qty)
        return round(score, 2)
    except Exception as e:
        return None

# --- CSV path ---
csv_path = os.path.join(os.path.dirname(__file__), 'demo_data.csv')

if not os.path.exists(csv_path):
    raise FileNotFoundError(f"CSV file not found at {csv_path}. Create demo_data.csv in app/")

# --- Read CSV and run demo ---
with open(csv_path, newline='', encoding='utf-8') as csvfile:
    reader = csv.DictReader(csvfile)
    for row in reader:
        product_name = row.get('product_name', 'Unknown Product')
        old_price = row.get('old_price', '0')
        old_qty = row.get('old_qty', '0')
        new_price = row.get('new_price', '0')
        new_qty = row.get('new_qty', '0')
        image_url = row.get('image_url', '')

        print(f"\n=== Demo for {product_name} ===")

        # --- Text analysis ---
        message = f"The price changed from {old_price} to {new_price} and quantity from {old_qty} to {new_qty}"
        try:
            text_analysis = explain_price_change(message)
            print("Text Analysis:")
            print(text_analysis['explanation'])
        except Exception as e:
            print(f"[Error in text analysis: {e}]")

        # --- Shrinkflation score ---
        score = shrinkflation_score(old_price, new_price, old_qty, new_qty)
        if score:
            print(f"Shrinkflation Score: {score}")
        else:
            print("Shrinkflation Score: N/A")

        # --- Image analysis ---
        if image_url:
            print("Image Analysis (OCR + AI):")
            try:
                extracted_text = extract_text_from_image(image_url)
                print("Extracted Text:", extracted_text)
                image_analysis = explain_price_change(extracted_text)
                print("Image Analysis Explanation:", image_analysis['explanation'])
            except Exception as e:
                print(f"[Error in image analysis: {e}]")
        else:
            print("No image URL provided.")
