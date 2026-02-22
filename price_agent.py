import os
from groq import Groq
from dotenv import load_dotenv
load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)


def extract_dealer_price_from_text(raw_text: str):
    """
    Calls LLM to extract dealer vehicle price from raw contract text.
    """

    prompt = f"""
You are an expert financial contract analyst.

From the following raw vehicle contract text:

----------------------------------------
{raw_text[:15000]}
----------------------------------------

Your task:

1. Identify the exact dealer vehicle price if clearly mentioned.
2. If multiple amounts exist, select the one representing:
   - Vehicle selling price
   - Ex-showroom price
   - Dealer price
   - Total vehicle cost before financing
3. Ignore:
   - Monthly EMI
   - Down payment
   - Processing fees
   - Late fees
   - Insurance
4. Identify the Dealer Price from this contract text. 
    If not explicitly labeled, return the most suitable market value.
    Return only the number.
5. If exact value not clearly stated, infer the most suitable vehicle price logically.
6. Return ONLY a JSON response in this format:

{{
  "dealer_price": 1234567,
  "confidence": "high" or "medium" or "low"
}}

IMPORTANT:
- Return only numeric value (no currency symbol)
- Do not add explanation
"""

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.2
    )

    result = response.choices[0].message.content

    import json
    return json.loads(result)
