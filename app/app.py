
import streamlit as st
import pandas as pd
import joblib
from pathlib import Path

# --------------------------------------------------
# 1. PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="House Price Predictor",
    page_icon="🏠",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# --------------------------------------------------
# 2. PROJECT PATHS
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent.parent

MODEL_PATH = BASE_DIR / "models" / "house_price_model.pkl"
DATA_PATH = BASE_DIR / "data" / "processed" / "house_price_cleaned.csv"


# --------------------------------------------------
# 3. LOAD MODEL AND DATA
# --------------------------------------------------

@st.cache_resource
def load_model():
    return joblib.load(MODEL_PATH)


@st.cache_data
def load_data():
    return pd.read_csv(DATA_PATH)


try:
    model = load_model()
    data = load_data()

    cities = sorted(data["city"].dropna().unique().tolist())
    state_zips = sorted(data["statezip"].dropna().unique().tolist())

except Exception as e:
    st.error(f"Unable to load the model or dataset: {e}")
    st.stop()


# --------------------------------------------------
# 4. CUSTOM DARK THEME
# --------------------------------------------------

st.markdown("""
<style>

/* Main application */
.stApp {
    background: #0B1120;
    color: #E5E7EB;
}

/* Main content width */
.block-container {
    max-width: 1250px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

/* Headings */
h1 {
    color: #F8FAFC !important;
    font-size: 2.4rem !important;
    font-weight: 750 !important;
}

h2, h3 {
    color: #E2E8F0 !important;
}

/* Paragraphs and labels */
p, label, .stMarkdown {
    color: #CBD5E1;
}

/* Input fields */
div[data-baseweb="input"] input,
div[data-baseweb="select"] > div,
div[data-baseweb="base-input"] input {
    background-color: #172338 !important;
    color: #F8FAFC !important;
    border-color: #334155 !important;
    border-radius: 8px !important;
}

/* Number input buttons */
div[data-testid="stNumberInput"] button {
    background-color: #24344D !important;
    color: #E2E8F0 !important;
    border-color: #334155 !important;
}

/* Select dropdown */
div[data-baseweb="popover"] {
    background-color: #172338 !important;
}

/* Section headings */
.section-heading {
    color: #60A5FA;
    font-size: 1.05rem;
    font-weight: 700;
    margin-bottom: 15px;
    padding-bottom: 8px;
    border-bottom: 1px solid #26364F;
}

/* Main information panel */
.info-panel {
    background: linear-gradient(135deg, #172338, #111C30);
    border: 1px solid #293B57;
    border-radius: 14px;
    padding: 22px;
    margin-bottom: 22px;
}

/* Prediction result */
.result-panel {
    background: linear-gradient(135deg, #132D4A, #10243B);
    border: 1px solid #2563A6;
    border-radius: 16px;
    padding: 28px;
    margin-top: 20px;
    text-align: center;
}

.result-label {
    color: #93C5FD;
    font-size: 0.95rem;
    font-weight: 600;
    margin-bottom: 8px;
}

.result-value {
    color: #F8FAFC;
    font-size: 2.5rem;
    font-weight: 800;
    margin-bottom: 8px;
}

.result-note {
    color: #A9BED6;
    font-size: 0.85rem;
}

/* Prediction button */
div.stButton > button {
    background: #2563EB;
    color: white;
    border: none;
    border-radius: 9px;
    padding: 12px 20px;
    font-weight: 700;
    min-height: 48px;
    transition: 0.2s ease;
}

div.stButton > button:hover {
    background: #1D4ED8;
    color: white;
    border: none;
}

/* Divider */
hr {
    border-color: #26364F;
}

/* Caption */
.stCaption {
    color: #94A3B8 !important;
}

</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# 5. HEADER
# --------------------------------------------------

st.markdown("""
<div style="margin-bottom: 25px;">
    <div style="color:#60A5FA; font-size:0.85rem;
                font-weight:700; letter-spacing:2px;">
        MACHINE LEARNING APPLICATION
    </div>
    <h1 style="margin-bottom:5px;">
        🏠 House Price Predictor
    </h1>
    <p style="color:#94A3B8; font-size:1rem;">
        Estimate property prices using a trained machine learning model.
    </p>
</div>
""", unsafe_allow_html=True)

# Model information
info1, info2, info3 = st.columns(3)

with info1:
    st.markdown("""
    <div class="info-panel">
        <div style="color:#94A3B8;font-size:0.85rem;">MODEL</div>
        <div style="color:#F8FAFC;font-size:1.1rem;font-weight:700;">
            Linear Regression
        </div>
    </div>
    """, unsafe_allow_html=True)

with info2:
    st.markdown("""
    <div class="info-panel">
        <div style="color:#94A3B8;font-size:0.85rem;">MODEL R² SCORE</div>
        <div style="color:#F8FAFC;font-size:1.1rem;font-weight:700;">
            71.47%
        </div>
    </div>
    """, unsafe_allow_html=True)

with info3:
    st.markdown("""
    <div class="info-panel">
        <div style="color:#94A3B8;font-size:0.85rem;">TRAINING DATA</div>
        <div style="color:#F8FAFC;font-size:1.1rem;font-weight:700;">
            4,549 Properties
        </div>
    </div>
    """, unsafe_allow_html=True)


# --------------------------------------------------
# 6. HOUSE INFORMATION FORM
# --------------------------------------------------

st.markdown(
    '<div class="section-heading">PROPERTY DETAILS</div>',
    unsafe_allow_html=True
)

col1, col2 = st.columns(2, gap="large")

with col1:

    st.markdown("**🏡 Interior & Property**")

    bedrooms = st.number_input(
        "Bedrooms",
        min_value=1,
        max_value=10,
        value=1
    )

    bathrooms = st.number_input(
        "Bathrooms",
        min_value=1.0,
        max_value=8.0,
        value=1.0,
        step=0.5
    )

    sqft_living = st.number_input(
        "Living Area (sqft)",
        min_value=300,
        max_value=10000,
        value=300
    )

    sqft_lot = st.number_input(
        "Lot Area (sqft)",
        min_value=500,
        max_value=100000,
        value=500
    )

    floors = st.number_input(
        "Number of Floors",
        min_value=1.0,
        max_value=4.0,
        value=1.0,
        step=0.5
    )

    sqft_above = st.number_input(
        "Area Above Ground (sqft)",
        min_value=300,
        max_value=10000,
        value=300
    )

    sqft_basement = st.number_input(
        "Basement Area (sqft)",
        min_value=0,
        max_value=5000,
        value=0
    )

    waterfront = st.selectbox(
        "Waterfront",
        options=[0, 1],
        format_func=lambda x: "No" if x == 0 else "Yes"
    )

    view = st.selectbox(
        "View Rating",
        options=[0, 1, 2, 3, 4]
    )

    condition = st.selectbox(
        "House Condition",
        options=[1, 2, 3, 4, 5],
        index=0
    )


with col2:

    st.markdown("**📍 Location & Property Age**")

    city = st.selectbox(
        "City",
        options=cities
    )

    statezip = st.selectbox(
        "State ZIP",
        options=state_zips
    )

    yr_built = st.number_input(
        "Year Built",
        min_value=1900,
        max_value=2014,
        value=1900
    )

    yr_renovated = st.number_input(
        "Year Renovated (0 if never renovated)",
        min_value=0,
        max_value=2014,
        value=0
    )

    st.markdown("**📅 Sale Information**")

    sale_month = st.selectbox(
        "Sale Month",
        options=[5, 6, 7],
        format_func=lambda x: {
            5: "May",
            6: "June",
            7: "July"
        }[x]
    )

    sale_day = st.number_input(
        "Sale Day",
        min_value=1,
        max_value=31,
        value=1
    )


# --------------------------------------------------
# 7. FEATURE ENGINEERING
# --------------------------------------------------

sale_year = 2014

is_renovated = int(yr_renovated > 0)

house_age = sale_year - yr_built

years_since_renovation = (
    sale_year - yr_renovated
    if is_renovated
    else 0
)


# --------------------------------------------------
# 8. PREDICTION
# --------------------------------------------------

st.divider()

st.markdown(
    '<div class="section-heading">PRICE ESTIMATION</div>',
    unsafe_allow_html=True
)

st.write(
    "Review the property details and generate an estimated house price."
)

if st.button("✨ Predict House Price", use_container_width=True):

    input_data = pd.DataFrame([{
        "bedrooms": bedrooms,
        "bathrooms": bathrooms,
        "sqft_living": sqft_living,
        "sqft_lot": sqft_lot,
        "floors": floors,
        "waterfront": waterfront,
        "view": view,
        "condition": condition,
        "sqft_above": sqft_above,
        "sqft_basement": sqft_basement,
        "yr_built": yr_built,
        "yr_renovated": yr_renovated,
        "city": city,
        "statezip": statezip,
        "sale_month": sale_month,
        "sale_day": sale_day,
        "house_age": house_age,
        "is_renovated": is_renovated,
        "years_since_renovation": years_since_renovation
    }])

    try:
        prediction = model.predict(input_data)[0]

        if prediction <= 0:
            st.warning(
                "The model generated a non-positive estimate. "
                "Please review the property details."
            )
        else:
            st.markdown(f"""
            <div class="result-panel">
                <div class="result-label">
                    ESTIMATED HOUSE PRICE
                </div>
                <div class="result-value">
                    ${prediction:,.2f}
                </div>
                <div class="result-note">
                    Prediction generated using the Linear Regression model
                </div>
            </div>
            """, unsafe_allow_html=True)

            st.success("House price prediction generated successfully.")

            st.caption(
                "Note: This is a machine learning estimate, "
                "not a guaranteed market value."
            )

    except Exception as e:
        st.error(f"Prediction failed: {e}")


# --------------------------------------------------
# 9. FOOTER
# --------------------------------------------------

st.divider()

st.markdown("""
<div style="text-align:center; color:#64748B;
            font-size:0.8rem; padding:10px;">
    Automated House Price Predictor
    <br>
    Built with Python, Scikit-learn and Streamlit
</div>
""", unsafe_allow_html=True)
