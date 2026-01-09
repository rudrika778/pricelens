import os
from dotenv import load_dotenv

# Azure Text Analytics
from azure.ai.textanalytics import TextAnalyticsClient
from azure.core.credentials import AzureKeyCredential

# Azure Computer Vision
from azure.cognitiveservices.vision.computervision import ComputerVisionClient
from msrest.authentication import CognitiveServicesCredentials
from io import BytesIO
import requests

# Load .env
load_dotenv()

# --- Text Analytics ---
text_key = os.getenv("AZURE_TEXT_KEY")
text_endpoint = os.getenv("AZURE_TEXT_ENDPOINT")

if not text_key or not text_endpoint:
    raise ValueError("Azure Text Analytics key or endpoint missing in .env!")

text_client = TextAnalyticsClient(
    endpoint=text_endpoint,
    credential=AzureKeyCredential(text_key)
)

def explain_price_change(message: str) -> dict:
    """
    Analyze a text description of price change and return sentiment + explanation
    """
    documents = [message]
    response = text_client.analyze_sentiment(
        documents=documents,
        show_opinion_mining=True
    )
    doc = response[0]
    sentiment = doc.sentiment
    confidence = doc.confidence_scores

    explanation = (
        f"The system detected a {sentiment} price-related sentiment. "
        f"Confidence — Positive: {confidence.positive:.2f}, "
        f"Neutral: {confidence.neutral:.2f}, "
        f"Negative: {confidence.negative:.2f}. "
        "This helps understand potential hidden inflation or price changes."
    )

    return {"sentiment": sentiment, "confidence": confidence, "explanation": explanation}

# --- Computer Vision OCR ---
cv_key = os.getenv("AZURE_COMPUTER_VISION_KEY")
cv_endpoint = os.getenv("AZURE_COMPUTER_VISION_ENDPOINT")

if not cv_key or not cv_endpoint:
    raise ValueError("Azure Computer Vision key or endpoint missing in .env!")

cv_client = ComputerVisionClient(
    endpoint=cv_endpoint,
    credentials=CognitiveServicesCredentials(cv_key)
)

def extract_text_from_image(image_url: str) -> str:
    """
    Download image from URL and extract text using Azure Computer Vision OCR
    """
    try:
        text_results = cv_client.read(image_url, raw=True)
        # Get operation location (async)
        operation_location = text_results.headers["Operation-Location"]
        operation_id = operation_location.split("/")[-1]

        import time
        while True:
            result = cv_client.get_read_result(operation_id)
            if result.status not in ['notStarted', 'running']:
                break
            time.sleep(1)

        extracted_text = ""
        if result.status == 'succeeded':
            for page in result.analyze_result.read_results:
                for line in page.lines:
                    extracted_text += line.text + " "
        return extracted_text.strip()
    except Exception as e:
        return f"[Error extracting text: {e}]"
