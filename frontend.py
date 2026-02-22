import streamlit as st
import requests

st.set_page_config(layout="wide")

# =============================
# GLOBAL STYLING (VIDEO STYLE)
# =============================
st.markdown("""
<style>

.stApp {
    background: linear-gradient(180deg, #f8fafc 0%, #eef2f7 100%);
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #0f172a;
}

[data-testid="stSidebar"] * {
    color: white !important;
}

/* Card */
.card {
    background: white;
    padding: 25px;
    border-radius: 16px;
    box-shadow: 0 8px 25px rgba(0,0,0,0.05);
    margin-bottom: 20px;
}

/* Hero */
.hero {
    padding: 40px;
    border-radius: 18px;
    background: linear-gradient(90deg, #1e3a8a, #2563eb);
    color: white;
    margin-bottom: 30px;
}

.metric-title {
    font-size: 14px;
    color: #6b7280;
    font-weight: 600;
}

.metric-value {
    font-size: 24px;
    font-weight: 700;
    color: #111827;
}
.card {
    background-color: white;
    padding: 20px;
    border-radius: 12px;
    box-shadow: 0 4px 10px rgba(0,0,0,0.05);
    margin-bottom: 15px;
}
.card-title {
    font-size: 14px;
    color: #64748b;
}
.card-value {
    font-size: 22px;
    font-weight: bold;
    margin-top: 5px;
}
.card-red { border-left: 6px solid #ef4444; }
.card-yellow { border-left: 6px solid #f59e0b; }
.card-green { border-left: 6px solid #10b981; }
.card-blue { border-left: 6px solid #3b82f6; }

.hero {
    background: linear-gradient(135deg, #2563eb, #7c3aed);
    padding: 50px 30px;
    border-radius: 16px;
    color: white;
    margin-bottom: 30px;
}
.hero h1 {
    font-size: 36px;
    margin-bottom: 10px;
}
.hero p {
    font-size: 18px;
    opacity: 0.9;
}

.feature-card {
    background-color: white;
    padding: 25px;
    border-radius: 14px;
    box-shadow: 0 4px 12px rgba(0,0,0,0.05);
    text-align: center;
    margin-bottom: 20px;
}
.feature-title {
    font-size: 18px;
    font-weight: 600;
    margin-top: 10px;
}
.feature-desc {
    font-size: 14px;
    color: #64748b;
    margin-top: 5px;
}

</style>
""", unsafe_allow_html=True)

# =============================
# SESSION STATE
# =============================
if "active_contract" not in st.session_state:
    st.session_state.active_contract = None

if "uploaded_filename" not in st.session_state:
    st.session_state.uploaded_filename = None

if "messages" not in st.session_state:
    st.session_state.messages = []

# =============================
# SIDEBAR
# =============================
st.sidebar.title("🚗 ContractCoach")

menu = st.sidebar.radio(
    "Navigation",
    ["Dashboard", "Contract Analysis", "Market Data", "VIN Lookup", "AI Assistant"]
)

# =============================
# DASHBOARD
# =============================
if menu == "Dashboard":
    st.title("AI Lease & Loan Contract Analyzer")
    st.info("Upload and analyze a contract to begin.")
    st.markdown("""
    <div class="hero">
        <h1>🚗 ContractCoach AI</h1>
        <p>Smart Lease & Loan Analysis with Market Intelligence</p>
    </div>
    """, unsafe_allow_html=True)

    st.subheader("🚀 Features")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
        <div class="feature-card">
            🔍
            <div class="feature-title">Contract Analysis</div>
            <div class="feature-desc">
            Extract 11 structured SLA fields instantly.
            </div>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class="feature-card">
            💰
            <div class="feature-title">Market Comparison</div>
            <div class="feature-desc">
            Compare dealer price with real-time market valuation.
            </div>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="feature-card">
            ⚠️
            <div class="feature-title">Risk Detection</div>
            <div class="feature-desc">
            Identify high-risk clauses and negotiation points.
            </div>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class="feature-card">
            🤖
            <div class="feature-title">AI Negotiation Assistant</div>
            <div class="feature-desc">
            Get India-focused negotiation strategies instantly.
            </div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("---")

    st.subheader("🛠 How It Works")

    step1, step2, step3 = st.columns(3)

    with step1:
        st.info("1️⃣ Upload your lease or loan contract PDF.")

    with step2:
        st.info("2️⃣ AI extracts terms, validates VIN & checks market value.")

    with step3:
        st.info("3️⃣ Get fairness score & negotiation guidance instantly.")

# =============================
# CONTRACT ANALYSIS
# =============================
elif menu == "Contract Analysis":

    st.title("Contract Analysis")

    uploaded_file = st.file_uploader(
        "Upload your car lease or loan contract (PDF)",
        type=["pdf"]
    )

    if uploaded_file is not None:
        st.session_state.uploaded_filename = uploaded_file.name

    if st.session_state.uploaded_filename:
        st.success(f"📄 Uploaded File: {st.session_state.uploaded_filename}")

    # 🔍 ANALYZE BUTTON
    if uploaded_file is not None:
        if st.button("Analyze Contract", key="analyze_btn"):

            files = {"file": uploaded_file}
            response = requests.post("http://127.0.0.1:8001/upload", files=files)

            data = response.json()

            # Debug (remove later if you want)
            # st.write("DEBUG RESPONSE:", data)

            st.session_state.active_contract = data
            st.success("Analysis Complete!")
            st.rerun()

    # =============================
    # 📊 SHOW RESULTS
    # =============================
    if st.session_state.active_contract:

        active = st.session_state.active_contract
        sla = active.get("sla_data", {})

        # ====================================
        # 🧾 1️⃣ SLA FIELDS FIRST
        # ====================================
        st.header("Extracted SLA Fields")

        def safe_currency(value):
            return f"${value:,.0f}" if isinstance(value, (int, float)) else "None"

        def safe_percent(value):
            return f"{value:.2f}%" if isinstance(value, (int, float)) else "None"

        def card(title, value, color="blue"):
            st.markdown(f"""
            <div class="card card-{color}">
                <div class="card-title">{title}</div>
                <div class="card-value">{value}</div>
            </div>
            """, unsafe_allow_html=True)

        col1, col2, col3 = st.columns(3)

        with col1:
            card("Monthly Payment", safe_currency(sla.get("monthly_payment")), "blue")
            card("Down Payment", safe_currency(sla.get("down_payment")), "blue")
            card("APR", safe_percent(sla.get("interest_rate_apr")),
                 "red" if (sla.get("interest_rate_apr") or 0) > 10 else "green")
            card("Lease Term", sla.get("lease_term_months") or "None", "blue")
            card("Residual Value", safe_currency(sla.get("residual_value")), "blue")

        with col2:
            card("Buyout Price", safe_currency(sla.get("buyout_price")), "blue")
            card("Mileage Allowance", sla.get("mileage_allowance") or "None", "blue")
            card("Warranty", sla.get("warranty_coverage") or "None", "blue")
            card("Early Termination", sla.get("early_termination_fee") or "None", "yellow")

        with col3:
            card("VIN", sla.get("vin_number") or "None", "blue")
            card("Vehicle Make", sla.get("vehicle_make") or "None", "blue")
            card("Vehicle Model", sla.get("vehicle_model") or "None", "blue")
            card("Vehicle Year", sla.get("vehicle_year") or "None", "blue")

        st.markdown("---")
# =============================
# MARKET DATA
# =============================
elif menu == "Market Data":

    st.title("Market Analysis")

    if not st.session_state.active_contract:
        st.warning("Upload and analyze a contract first.")
    else:

        active = st.session_state.active_contract
        sla = active.get("sla_data", {})

        dealer_price = active.get("dealer_market_price")
        market_price = active.get("market_average_price")
        fairness_score = active.get("fairness_score")
        difference = active.get("price_difference")
        verdict = active.get("verdict")

        # -----------------------------
        # Market Comparison
        # -----------------------------
        st.header("💰 Market Comparison")

        colA, colB, colC = st.columns(3)

        with colA:
            st.metric("Dealer Price",
                      f"₹{dealer_price:,.0f}" if dealer_price else "None")

        with colB:
            st.metric("Market Average",
                      f"₹{market_price:,.0f}" if market_price else "None")

        with colC:
            st.metric("Price Difference",
                      f"₹{difference:,.0f}" if difference else "None")

        # -----------------------------
        # Fairness Score
        # -----------------------------
        st.markdown("### 🎯 Fairness Score")

        if fairness_score is not None:

            st.metric("Score", f"{fairness_score:.2f}%")
            st.progress(int(fairness_score))

            if verdict == "Excellent":
                st.success("🟢 Excellent Deal")
            elif verdict == "Fair":
                st.warning("🟡 Fair Deal")
            else:
                st.error("🔴 Overpriced")

        else:
            st.info("Market comparison not available.")

        st.markdown("---")

        # -----------------------------
        # Price Chart
        # -----------------------------
        if dealer_price and market_price:

            import plotly.graph_objects as go

            st.markdown("### 📊 Price Comparison Chart")

            fig = go.Figure()

            fig.add_bar(
                x=["Dealer Price"],
                y=[dealer_price],
                name="Dealer Price"
            )

            fig.add_bar(
                x=["Market Average"],
                y=[market_price],
                name="Market Average"
            )

            fig.update_layout(
                barmode="group",
                height=400,
                yaxis_title="Amount (₹)"
            )

            st.plotly_chart(fig, use_container_width=True)

# =============================
# VIN LOOKUP
# =============================
elif menu == "VIN Lookup":

    st.title("🔎 VIN Lookup Report")

    if not st.session_state.active_contract:
        st.warning("Analyze a contract first.")
    else:

        active = st.session_state.active_contract
        vin_data = active.get("vin_lookup", {})

        if not vin_data:
            st.info("No VIN information available.")
        else:

            st.header("Vehicle Identification Details")

            # Helper card
            def vin_card(title, value):
                st.markdown(f"""
                <div class="card card-blue">
                    <div class="card-title">{title}</div>
                    <div class="card-value">{value}</div>
                </div>
                """, unsafe_allow_html=True)

            col1, col2, col3 = st.columns(3)

            with col1:
                vin_card("VIN", vin_data.get("vin") or "N/A")
                vin_card("Make", vin_data.get("make") or "N/A")
                vin_card("Model", vin_data.get("model") or "N/A")

            with col2:
                vin_card("Year", vin_data.get("year") or "N/A")
                vin_card("Body Class", vin_data.get("body_class") or "N/A")
                vin_card("Fuel Type", vin_data.get("fuel_type") or "N/A")

            with col3:
                vin_card("Engine", vin_data.get("engine") or "N/A")
                vin_card("Manufacturer", vin_data.get("manufacturer") or "N/A")
                vin_card("Plant Country", vin_data.get("plant_country") or "N/A")

            st.markdown("---")

            # RAW DATA EXPANDER (optional but useful)
            with st.expander("📄 Full VIN JSON"):
                st.json(vin_data)
# =============================
# AI ASSISTANT
# =============================
elif menu == "AI Assistant":

    st.title("AI Negotiation Assistant")

    if not st.session_state.active_contract:
        st.warning("Please analyze a contract first.")
    else:

        if len(st.session_state.messages) == 0:
            with st.chat_message("assistant"):
                st.write("I'm your negotiation assistant. Ask me about uploaded contract.")

        for msg in st.session_state.messages:
            with st.chat_message(msg["role"]):
                st.write(msg["content"])

        user_input = st.chat_input("Ask negotiation strategy...")

        if user_input:

            st.session_state.messages.append({
                "role": "user",
                "content": user_input
            })

            payload = {
                "contract_id": st.session_state.active_contract["contract_id"],
                "query": user_input
            }

            response = requests.post(
                "http://127.0.0.1:8001/chat",
                json=payload
            )

            result = response.json()
            reply = result.get("response", "No response")

            st.session_state.messages.append({
                "role": "assistant",
                "content": reply
            })

            st.rerun()