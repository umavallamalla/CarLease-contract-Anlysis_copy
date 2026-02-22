import os
from groq import Groq
from dotenv import load_dotenv

# -----------------------------
# LOAD ENV
# -----------------------------
load_dotenv(override=True)

API_KEY = os.getenv("GROQ_API_KEY")
print("AI AGENT KEY FOUND:", API_KEY is not None)

client = Groq(api_key=API_KEY)

print("FULL KEY:", os.getenv("GROQ_API_KEY"))
print("KEY LENGTH:", len(os.getenv("GROQ_API_KEY")))

# =====================================================
# NEGOTIATION CHAT FUNCTION
# =====================================================
def ask_contract_question(query: str, contract_data: dict, history=None):

    try:
        print("🤖 NEGOTIATION AI RUNNING...")

        # ---------------------------
        # CONTRACT CONTEXT
        # ---------------------------
        context = f"""
Contract Data:
{contract_data}
"""

        # ---------------------------
        # SYSTEM PROMPT
        # ---------------------------
        messages = [
            {
                "role": "system",
                "content": """
You are an AI Car Lease Negotiation Expert for the Indian market.

Rules:
- Use ONLY the provided contract data.
- Give practical negotiation advice.
- Be concise and professional.
- Avoid generic responses.
"""
            },
            {
                "role": "system",
                "content": context
            }
        ]

        # ---------------------------
        # CHAT MEMORY (optional)
        # ---------------------------
        if history:
            for msg in history:
                if msg["role"] in ["user", "assistant"]:
                    messages.append(msg)

        # ---------------------------
        # USER QUESTION
        # ---------------------------
        messages.append({
            "role": "user",
            "content": query
        })

        # ---------------------------
        # GROQ CALL
        # ---------------------------
        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=messages,
            temperature=0.3
        )

        reply = response.choices[0].message.content

        print("✅ NEGOTIATION RESPONSE GENERATED")

        return reply

    except Exception as e:
        print("🔥 CHAT AGENT ERROR:", e)
        return "AI failed to respond."