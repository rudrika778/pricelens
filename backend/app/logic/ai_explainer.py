# logic/ai_explainer.py
import streamlit as st
import openai
import base64
import requests
from io import BytesIO
from PIL import Image
import json

# -----------------------------
# Load OpenAI API key from Streamlit secrets
# -----------------------------
api_key = st.secrets["OPENAI_API_KEY"]
openai.api_key = api_key

# -----------------------------
# GPT-based Price Change Explanation
# -----------------------------
def explain_price_change(message: str) -> dict:
    """
    Analyze a text description of price change using OpenAI GPT and return:
    - sentiment (Positive, Neutral, Negative)
    - confidence score (0-1)
    - explanation
    """

    prompt = (
        f"Analyze the following price change description and provide:\n"
        f"1. Overall sentiment (Positive, Neutral, Negative)\n"
        f"2. Confidence score (0-1)\n"
        f"3. Explanation of why this price change may have occurred\n\n"
        f"Text: {message}\n\n"
        f"Respond ONLY in JSON format like:\n"
        f"{{'sentiment': '', 'confidence': 0.0, 'explanation': ''}}"
    )

    try:
        response = openai.ChatCompletion.create(
            model="gpt-4",
            messages=[{"role": "user", "content": prompt}],
            temperature=0
        )

        gpt_text = response.choices[0].message.content

        # Convert GPT JSON string to Python dict
        result = json.loads(gpt_text)
        return result

    except Exception as e:
        return {
            "sentiment": "error",
            "confidence": 0.0,
            "explanation": f"[Error: {e}]"
        }

# -----------------------------
# GPT-based OCR from Image
# -----------------------------
def extract_text_from_image(image_url: str) -> str:
    """
    Extract text from an image using OpenAI GPT Vision (if enabled) or return error
    """
    try:
        # Download image
        response = requests.get(image_url)
        image_bytes = BytesIO(response.content)

        # Convert image to base64
        image_b64 = base64.b64encode(image_bytes.read()).decode("utf-8")

        # GPT Prompt
        prompt = "Extract all text from this image and return it as plain text."
        response = openai.ChatCompletion.create(
            model="gpt-4o-mini",  # GPT model with vision support
            messages=[
                {"role": "user", "content": prompt},
                {"role": "user", "content": f"data:image/png;base64,{image_b64}"}
            ]
        )

        extracted_text = response.choices[0].message.content
        return extracted_text

    except Exception as e:
        return f"[Error extracting text: {e}]"

# -----------------------------
# Example usage (can remove in production)
# -----------------------------
if __name__ == "__main__":
    test_text = "The price of milk increased by 10% this month."
    result = explain_price_change(test_text)
    print("GPT Analysis:", result)

    test_image = "https://example.com/sample-image.png"
    text_from_image = extract_text_from_image(test_image)
    print("Extracted Text:", text_from_image)
