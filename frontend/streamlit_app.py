
import os
import requests
import streamlit as st

# =========================================================
# PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="TourQuote | Sri Lanka Travel",
    page_icon="🌴",
    layout="wide",
    initial_sidebar_state="expanded"
)

API_URL = "http://127.0.0.1:8000"


# =========================================================
# CUSTOM CSS
# =========================================================

st.markdown("""
<style>

/* Main application */
.stApp {
    background: #F5F8F6;
    color: #18352D;
    font-family: 'Segoe UI', sans-serif;
}

/* Main content width */
.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1400px;
}

/* Headings */
h1, h2, h3 {
    color: #153D32 !important;
    font-weight: 700 !important;
}

/* Paragraphs */
p, label, li {
    color: #435B52;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background: #123D32;
}

section[data-testid="stSidebar"] * {
    color: #FFFFFF !important;
}

section[data-testid="stSidebar"] .stSelectbox div {
    color: #18352D !important;
}

/* Buttons */
.stButton > button {
    border-radius: 10px;
    min-height: 43px;
    font-weight: 600;
    border: 1px solid #D8E6DF;
    transition: all 0.2s ease;
}

.stButton > button[kind="primary"] {
    background: #087F5B;
    color: white;
    border: none;
}

.stButton > button[kind="primary"]:hover {
    background: #066B4D;
    border: none;
    color: white;
}

/* Input fields */
.stTextArea textarea,
.stTextInput input {
    border-radius: 10px !important;
    background: #FFFFFF !important;
    color: #18352D !important;
    border: 1px solid #D5E3DC !important;
}

/* Select box */
.stSelectbox div[data-baseweb="select"] {
    border-radius: 10px;
}

/* Tabs */
.stTabs [data-baseweb="tab-list"] {
    gap: 12px;
    border-bottom: 1px solid #DCE8E1;
}

.stTabs [data-baseweb="tab"] {
    border-radius: 9px 9px 0 0;
    padding: 12px 18px;
    font-weight: 600;
}

.stTabs [aria-selected="true"] {
    color: #087F5B !important;
}

/* Hero section */
.hero {
    background: linear-gradient(115deg, #123D32, #087F5B);
    border-radius: 20px;
    padding: 35px 40px;
    color: white;
    margin-bottom: 25px;
    position: relative;
    overflow: hidden;
}

.hero h1 {
    color: white !important;
    font-size: 38px;
    margin-bottom: 10px;
}

.hero p {
    color: #E0F2E9 !important;
    font-size: 16px;
    max-width: 650px;
}

.hero-tag {
    display: inline-block;
    background: rgba(255,255,255,0.15);
    padding: 7px 13px;
    border-radius: 20px;
    font-size: 12px;
    color: white;
    margin-bottom: 14px;
}

/* Information cards */
.info-card {
    background: white;
    border: 1px solid #E1EBE5;
    border-radius: 15px;
    padding: 20px;
    min-height: 125px;
    box-shadow: 0 3px 12px rgba(20,60,45,0.04);
    margin-bottom: 12px;
}

.info-card h3 {
    font-size: 15px;
    margin: 0 0 10px 0;
    color: #60766C !important;
}

.info-card .number {
    font-size: 28px;
    font-weight: 750;
    color: #087F5B;
}

/* Vehicle cards */
.vehicle-card {
    background: white;
    border: 1px solid #E1EBE5;
    border-radius: 15px;
    padding: 20px;
    margin-bottom: 12px;
}

.vehicle-icon {
    font-size: 30px;
}

.vehicle-card h3 {
    font-size: 18px;
    margin: 8px 0;
}

.price {
    color: #087F5B;
    font-size: 23px;
    font-weight: 750;
}

/* Section labels */
.section-label {
    color: #087F5B;
    font-size: 12px;
    letter-spacing: 1.5px;
    font-weight: 700;
    text-transform: uppercase;
    margin-bottom: 5px;
}

/* Quote result */
.quote-box {
    background: #E8F5EE;
    border: 1px solid #C7E7D4;
    border-radius: 14px;
    padding: 20px;
    margin: 12px 0;
}

/* Footer */
.footer {
    text-align: center;
    color: #82958B;
    font-size: 12px;
    padding: 25px 0 5px 0;
}

/* Hide Streamlit decoration */
#MainMenu {
    visibility: hidden;
}

footer {
    visibility: hidden;
}

</style>
""", unsafe_allow_html=True)


# =========================================================
# API FUNCTIONS
# =========================================================

def get_agencies():
    response = requests.get(
        f"{API_URL}/agencies/",
        timeout=10
    )
    response.raise_for_status()
    return response.json()


def get_agency(agency_id):
    response = requests.get(
        f"{API_URL}/agencies/{agency_id}",
        timeout=10
    )
    response.raise_for_status()
    return response.json()


def generate_quote(agency_id, message):
    response = requests.post(
        f"{API_URL}/generate-quote",
        json={
            "agency_id": agency_id,
            "tourist_message": message
        },
        timeout=90
    )
    response.raise_for_status()
    return response.json()


def ask_question(agency_id, question):
    response = requests.post(
        f"{API_URL}/quote-qa/",
        json={
            "agency_id": agency_id,
            "question": question
        },
        timeout=90
    )
    response.raise_for_status()
    return response.json()


# =========================================================
# HELPER FUNCTIONS
# =========================================================

SAMPLE_ONE = (
    "Hi, we are 4 adults arriving Nov 10 "
    "for 5 days. Want Kandy, Ella and Mirissa. "
    "Need a van. How much?"
)

SAMPLE_TWO = (
    "Hello, we are 2 passengers. "
    "We need a vehicle for 3 days. "
    "Please send us your best quotation."
)


def load_sample(message):
    st.session_state["tourist_message"] = message


def show_api_error(exc):
    st.error("Something went wrong while communicating with the backend.")

    if exc.response is not None:
        try:
            details = exc.response.json()
            st.error(
                details.get("detail", "Unknown backend error.")
            )
        except ValueError:
            st.code(exc.response.text)
    else:
        st.caption(str(exc))


def vehicle_icon(vehicle_type):
    vehicle_type = vehicle_type.lower()

    if "van" in vehicle_type:
        return "🚐"

    if "bus" in vehicle_type:
        return "🚌"

    if "suv" in vehicle_type:
        return "🚙"

    if "sedan" in vehicle_type:
        return "🚘"

    return "🚗"


# =========================================================
# HERO SECTION
# =========================================================

st.markdown("""
<div class="hero">
    <div class="hero-tag">🇱🇰 MADE FOR SRI LANKAN TOUR OPERATORS</div>
    <h1>🌴 TourQuote</h1>
    <p>
        Turn tourist WhatsApp inquiries into professional travel
        quotations. Manage agencies, calculate trip prices and
        answer tourist questions with AI assistance.
    </p>
</div>
""", unsafe_allow_html=True)


# =========================================================
# LOAD AGENCIES
# =========================================================

try:
    agencies = get_agencies()

except requests.RequestException as exc:
    st.error(
        "Cannot connect to the backend. "
        "Please start your FastAPI server first."
    )
    st.code(str(exc))
    st.stop()


if not agencies:
    st.warning("No agencies are currently available.")
    st.stop()


# =========================================================
# SIDEBAR
# =========================================================

st.sidebar.markdown(
    "<h2 style='color:white;'>🌴 TourQuote</h2>",
    unsafe_allow_html=True
)

st.sidebar.caption("TRAVEL MANAGEMENT PLATFORM")

st.sidebar.divider()

st.sidebar.markdown("### 🏢 Agency Selection")

agency_options = {
    agency["name"]: agency["id"]
    for agency in agencies
}

selected_agency_name = st.sidebar.selectbox(
    "Choose your tour agency",
    list(agency_options.keys())
)

selected_agency_id = agency_options[selected_agency_name]

st.sidebar.divider()

st.sidebar.markdown("### ⚙️ System Status")

st.sidebar.success("Backend Connected")

st.sidebar.markdown(
    f"**Active Agency:**  \n{selected_agency_name}"
)

st.sidebar.caption(
    "Each agency's vehicles and policies are retrieved "
    "from its own database records."
)

st.sidebar.divider()

st.sidebar.caption("TourQuote | AI Travel Assistant")


# =========================================================
# FETCH SELECTED AGENCY
# =========================================================

try:
    agency = get_agency(selected_agency_id)

except requests.RequestException as exc:
    show_api_error(exc)
    st.stop()


# =========================================================
# DASHBOARD OVERVIEW
# =========================================================

st.markdown(
    '<div class="section-label">YOUR WORKSPACE</div>',
    unsafe_allow_html=True
)

st.subheader(f"Welcome to {selected_agency_name} 👋")

st.write(
    "Manage your travel services and handle tourist inquiries "
    "from one place."
)

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown(f"""
    <div class="info-card">
        <h3>🚗 Registered Vehicles</h3>
        <div class="number">{len(agency["vehicles"])}</div>
        <p>Available fleet records</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown(f"""
    <div class="info-card">
        <h3>📋 Agency Policies</h3>
        <div class="number">{len(agency["policies"])}</div>
        <p>Stored policy records</p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="info-card">
        <h3>🤖 AI Assistance</h3>
        <div class="number">Active</div>
        <p>Quotation and Q&A services</p>
    </div>
    """, unsafe_allow_html=True)


st.divider()


# =========================================================
# MAIN TABS
# =========================================================

tab1, tab2, tab3 = st.tabs([
    "🏢  Agency Overview",
    "💬  Generate a Quote",
    "🤖  Tourist Assistant"
])


# =========================================================
# TAB 1 - AGENCY OVERVIEW
# =========================================================

with tab1:

    st.header("Explore Your Agency")

    st.write(
        "View the registered vehicles, pricing and policies "
        "for the selected tour operator."
    )

    st.subheader("🚘 Our Vehicle Fleet")

    vehicles = agency.get("vehicles", [])

    if not vehicles:
        st.info("No vehicles registered for this agency.")

    else:

        vehicle_columns = st.columns(
            min(3, len(vehicles))
        )

        for index, vehicle in enumerate(vehicles):

            with vehicle_columns[index % len(vehicle_columns)]:

                st.markdown(f"""
                <div class="vehicle-card">
                    <div class="vehicle-icon">
                        {vehicle_icon(vehicle["vehicle_type"])}
                    </div>
                    <h3>{vehicle["name"]}</h3>
                    <p>{vehicle["vehicle_type"]}</p>
                    <p>👥 Capacity: {vehicle["max_passengers"]} passengers</p>
                    <div class="price">
                        ${float(vehicle["daily_rate"]):,.2f}
                    </div>
                    <p>Per day</p>
                </div>
                """, unsafe_allow_html=True)

    st.divider()

    st.subheader("📋 Travel Policies")

    policies = agency.get("policies", [])

    if not policies:
        st.info("No policies available.")

    else:

        for policy in policies:

            with st.expander(
                f"📌 {policy['category']}"
            ):
                st.write(policy["content"])

    st.divider()

    st.subheader("💬 WhatsApp Communication Settings")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("**Communication Tone**")
        st.info(agency.get("whatsapp_tone", "Not configured"))

    with col2:
        st.markdown("**Message Signature**")
        st.info(agency.get("whatsapp_signature", "Not configured"))


# =========================================================
# TAB 2 - QUOTE GENERATOR
# =========================================================

with tab2:

    st.header("💬 Create a Travel Quotation")

    st.write(
        "Paste a tourist's WhatsApp inquiry. "
        "The AI will extract trip information and prepare a quotation."
    )

    st.markdown("### ✨ Try a Sample Inquiry")

    sample_col1, sample_col2 = st.columns(2)

    with sample_col1:
        st.button(
            "👨‍👩‍👧 Family Tour",
            on_click=load_sample,
            args=(SAMPLE_ONE,),
            use_container_width=True
        )

    with sample_col2:
        st.button(
            "🚗 Short Trip",
            on_click=load_sample,
            args=(SAMPLE_TWO,),
            use_container_width=True
        )

    st.divider()

    if "tourist_message" not in st.session_state:
        st.session_state["tourist_message"] = ""

    tourist_message = st.text_area(
        "📩 Tourist WhatsApp Message",
        key="tourist_message",
        height=160,
        placeholder=(
            "Example: Hi, we are 4 adults arriving in Sri Lanka "
            "for 5 days. We want to visit Kandy and Ella. "
            "Can you provide a van quotation?"
        )
    )

    generate_button = st.button(
        "✨ Generate Travel Quotation",
        type="primary",
        use_container_width=True
    )

    if generate_button:

        if not tourist_message.strip():
            st.warning("Please enter a tourist inquiry first.")

        else:

            try:
                with st.spinner(
                    "🤖 Analysing the tourist inquiry and preparing the quotation..."
                ):

                    result = generate_quote(
                        selected_agency_id,
                        tourist_message
                    )

                st.session_state["quote_result"] = result
                st.session_state["quote_agency_id"] = selected_agency_id

                st.success("Your quotation has been generated!")

            except requests.RequestException as exc:
                show_api_error(exc)

    # Display quotation
    result = st.session_state.get("quote_result")

    if result and st.session_state.get("quote_agency_id") == selected_agency_id:

        st.divider()

        st.header("📄 Your Quotation")

        status = result.get("status", "Generated")

        st.success(f"Quotation status: {status}")

        trip_details = result.get("trip_details", {})

        st.subheader("🧳 Extracted Trip Details")

        st.json(trip_details)

        price = result.get("price_breakdown")

        if price:

            st.subheader("💰 Price Breakdown")

            col1, col2, col3 = st.columns(3)

            with col1:
                st.metric(
                    "Travel Duration",
                    f'{price.get("days", 0)} days'
                )

            with col2:
                st.metric(
                    "Daily Rate",
                    f'${float(price.get("daily_rate", 0)):,.2f}'
                )

            with col3:
                st.metric(
                    "Total Price",
                    f'${float(price.get("total_price", 0)):,.2f}'
                )

            st.markdown(f"""
            <div class="quote-box">
                <h3>🚐 Selected Vehicle</h3>
                <h2>{price.get("vehicle", "Not selected")}</h2>
                <p>{price.get("calculation", "")}</p>
            </div>
            """, unsafe_allow_html=True)

        missing = result.get("missing_information", [])

        if missing:
            st.warning(
                "Additional information required: "
                + ", ".join(missing)
            )

        warnings = result.get("warnings", [])

        for warning in warnings:
            st.warning(warning)

        st.divider()

        st.subheader("📱 WhatsApp-Ready Message")

        whatsapp_message = result.get(
            "whatsapp_message",
            "No WhatsApp message was returned."
        )

        st.text_area(
            "Quotation message",
            value=whatsapp_message,
            height=220
        )

        st.button(
            "📋 Copy Message",
            on_click=lambda: st.toast(
                "Select and copy the message from the text area."
            )
        )


# =========================================================
# TAB 3 - TOURIST Q&A
# =========================================================

with tab3:

    st.header("🤖 Tourist Information Assistant")

    st.write(
        "Answer tourist questions using the selected agency's "
        "stored travel policies."
    )

    st.info(
        f"Currently answering questions for: {selected_agency_name}"
    )

    history_key = "qa_history_" + selected_agency_id

    if history_key not in st.session_state:
        st.session_state[history_key] = []

    # Display chat history
    for chat in st.session_state[history_key]:

        with st.chat_message(chat["role"]):
            st.write(chat["content"])

    question = st.chat_input(
        "Ask about cancellation, payments, inclusions or exclusions..."
    )

    if question:

        st.session_state[history_key].append({
            "role": "user",
            "content": question
        })

        with st.chat_message("user"):
            st.write(question)

        with st.chat_message("assistant"):

            with st.spinner("🔎 Checking agency information..."):

                try:

                    response = ask_question(
                        selected_agency_id,
                        question
                    )

                    answer = response.get(
                        "answer",
                        "No answer was returned."
                    )

                    st.write(answer)

                    st.session_state[history_key].append({
                        "role": "assistant",
                        "content": answer
                    })

                except requests.RequestException as exc:

                    show_api_error(exc)


# =========================================================
# FOOTER
# =========================================================

st.divider()

st.markdown("""
<div class="footer">
    🌴 <b>TourQuote</b> |
    AI-Powered Multi-Agency Tour Quote & Q&A Assistant
    <br><br>
    Built as an AI & Data Engineering Technical Assessment Prototype
    <br>
    © 2026 TourQuote
</div>
""", unsafe_allow_html=True)
