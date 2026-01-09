from fastapi import FastAPI, Query
from app.logic.ai_explainer import explain_price_change, extract_text_from_image

app = FastAPI(
    title="PriceLens API",
    description="AI-powered price transparency engine",
    version="1.0.0"
)

@app.get("/")
def root():
    return {"status": "PriceLens backend running"}

# -------------------------------
# 1️⃣ Text explanation endpoint
# -------------------------------
@app.get("/explain")
def explain(
    message: str = Query(..., description="Price change description")
):
    result = explain_price_change(message)
    return {
        "input": message,
        "analysis": result
    }

# -------------------------------
# 2️⃣ Image explanation endpoint
# -------------------------------
@app.get("/explain-image")
def explain_image(
    image_url: str = Query(..., description="Public URL of product image")
):
    extracted_text = extract_text_from_image(image_url)
    analysis = explain_price_change(extracted_text)

    return {
        "image_text": extracted_text,
        "analysis": analysis
    }
