import os
import json
import re
from pathlib import Path
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("GROQ_API_KEY")

print("CHAT AGENT KEY FOUND:", API_KEY is not None)

client = Groq(api_key=API_KEY)
print("KEY VALUE:", API_KEY[:10])

def extract_lease_data(raw_text: str):

    prompt = f"""
You are a financial contract extraction engine.

From the following vehicle lease/loan contract text:

----------------------------------------
{raw_text}
----------------------------------------

Extract ONLY the following fields in valid JSON format:

{{
  "vin_number": "",
  "vehicle_make": "",
  "vehicle_model": "",
  "vehicle_year": null,
  "monthly_payment": null,
  "down_payment": null,
  "interest_rate_apr": null,
  "lease_term_months": null,
  "residual_value": null,
  "buyout_price": null,
  "mileage_allowance": null,
  "early_termination_fee": "",
  "maintenance_responsibilities": "",
  "warranty_coverage": "",
  "dealer_price": null
}}

IMPORTANT:
- Return ONLY valid JSON
- No explanations
- No extra text
- No markdown
"""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.1
    )

    result = response.choices[0].message.content

    print("🔎 RAW AI RESPONSE:")
    print(result)

    result = result.strip()

    # Remove markdown if present
    if result.startswith("```"):
        result = re.sub(r"```json|```", "", result).strip()

    try:
        return json.loads(result)
    except Exception as e:
        print("❌ JSON Parsing Failed:", e)
        return {}
