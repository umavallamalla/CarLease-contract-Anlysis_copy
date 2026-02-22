import requests
import os
from dotenv import load_dotenv

load_dotenv()

MARKETCHECK_API_KEY = os.getenv("MARKETCHECK_API_KEY")

USD_TO_INR = 83.0  # Change manually if needed

def convert_to_inr(price, currency="USD"):
    if not price:
        return None

    if currency == "USD":
        return round(price * USD_TO_INR, 2)

    return price

# ================= VIN DECODE =================
def decode_vin_marketcheck(vin: str):
    try:
        url = f"https://api.marketcheck.com/v2/decode/car/{vin}/specs"
        params = {"api_key": MARKETCHECK_API_KEY}

        response = requests.get(url, params=params)
        response.raise_for_status()

        data = response.json()
        build = data.get("build", {})

        return {
            "year": build.get("year"),
            "make": build.get("make"),
            "model": build.get("model"),
            "trim": build.get("trim")
        }

    except Exception as e:
        print("VIN Decode Error:", str(e))
        return None


# ================= PRICE PREDICTION =================
def get_predicted_price(make, model, year, trim, miles):

    try:
        url = "https://api.marketcheck.com/v2/predict/car/price"

        # Always define params FIRST
        params = {
            "api_key": MARKETCHECK_API_KEY,
            "make": make,
            "model": model,
            "year": year,
            "miles": miles,
            "car_type": "used"
        }

        # Add trim ONLY if provided
        if trim:
            params["trim"] = trim

        response = requests.get(url, params=params)
        response.raise_for_status()

        data = response.json()

        if not data:
            return None

        return {
            "predicted_price": data.get("predicted_price"),
            "price_low": data.get("price_range_low"),
            "price_high": data.get("price_range_high")
        }

    except Exception as e:
        print("Price Prediction Error:", str(e))
        return None


# ================= FAIRNESS ENGINE =================
def calculate_fairness(contract_price, predicted_price, apr, fees, term_months):

    # Safety fallback
    contract_price = contract_price or 0
    predicted_price = predicted_price or 0
    apr = apr or 0
    fees = fees or 0
    term_months = term_months or 0

    # ======================
    # 1️⃣ PRICE SCORE (40%)
    # ======================
    if predicted_price == 0:
        price_score = 50
    else:
        difference_percent = ((contract_price - predicted_price) / predicted_price) * 100

        if difference_percent > 0:
            price_score = max(0, 100 - (difference_percent * 3))
        else:
            price_score = min(105, 100 + abs(difference_percent))

    # ======================
    # 2️⃣ APR SCORE (25%)
    # ======================
    if apr > 10:
        apr_score = max(0, 100 - ((apr - 10) * 15))
    elif 8 <= apr <= 10:
        apr_score = max(0, 100 - ((apr - 8) * 10))
    elif 6 <= apr < 8:
        apr_score = max(0, 100 - ((apr - 6) * 5))
    else:
        apr_score = 100

    # ======================
    # 3️⃣ FEES SCORE (15%)
    # ======================
    if fees > 2000:
        fees_score = 70
    elif 1000 <= fees <= 2000:
        fees_score = 80
    else:
        fees_score = 90

    # ======================
    # 4️⃣ TERM SCORE (20%)
    # ======================
    if term_months < 12:
        term_score = 70
    elif term_months > 72:
        term_score = 75
    elif 60 <= term_months <= 72:
        term_score = 90
    else:
        term_score = 100

    # ======================
    # FINAL WEIGHTED SCORE
    # ======================
    final_score = (
        (price_score * 0.40) +
        (apr_score * 0.25) +
        (fees_score * 0.15) +
        (term_score * 0.20)
    )

    return {
        "final_score": round(final_score, 2),
        "breakdown": {
            "price_score": round(price_score, 2),
            "apr_score": round(apr_score, 2),
            "fees_score": round(fees_score, 2),
            "term_score": round(term_score, 2)
        }
    }
