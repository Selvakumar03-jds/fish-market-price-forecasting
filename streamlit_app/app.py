import streamlit as st
import requests
from PIL import Image

# ==================================================
# PAGE CONFIG
# ==================================================

st.set_page_config(
    page_title="Fish Market Intelligence",
    page_icon="🐟",
    layout="wide"
)

# ==================================================
# CUSTOM CSS
# ==================================================

st.markdown("""
<style>

.main{
    padding-top:1rem;
}

.big-title{
    font-size:42px;
    font-weight:700;
    color:#0891B2;
}

.prediction-card{

    background:linear-gradient(
        135deg,
        #10B981,
        #059669
    );

    color:white;

    padding:30px;

    border-radius:20px;

    text-align:center;

    box-shadow:0px 4px 20px rgba(0,0,0,0.2);
}

[data-testid="stSidebar"]{
    background-color:#0F172A;
}


.stButton>button{

    background-color:#0891B2;
    color:white;

    font-size:18px;
    font-weight:bold;

    border-radius:10px;

    height:60px;
    width:100%;
}

.stButton>button:hover{

    background-color:#0E7490;
    color:white;
}

</style>
""", unsafe_allow_html=True)

# ==================================================
# TITLE
# ==================================================

st.markdown(
    '<p class="big-title">🐟 Fish Market Intelligence Platform</p>',
    unsafe_allow_html=True
)

st.caption(
    "AI Powered Fish Price Forecasting System"
)

st.divider()

# ==================================================
# KPI CARDS
# ==================================================

c1,c2,c3 = st.columns(3)

c1.metric(
    "Markets",
    "4"
)

c2.metric(
    "Fish Types",
    "5"
)

c3.metric(
    "Model Accuracy",
    "99.95%"
)

st.divider()

# ==================================================
# SIDEBAR
# ==================================================

st.sidebar.title("Forecast Controls")

fish_type = st.sidebar.selectbox(
    "Fish Type",
    [
        "Tuna",
        "Seer Fish",
        "Sardine",
        "Prawn",
        "Crab"
    ]
)

market = st.sidebar.selectbox(
    "Market",
    [
        "Madurai",
        "Chennai",
        "Thoothukudi",
        "Nagapattinam"
    ]
)

# ==================================================
# IMAGE MAPPING
# ==================================================

fish_images = {

    "Tuna":
    "assets/tuna_whole.webp",

    "Seer Fish":
    "assets/Seer_Fish.webp",

    "Sardine":
    "assets/sardine.webp",

    "Prawn":
    "assets/prawn.webp",

    "Crab":
    "assets/crab.webp"
}

# ==================================================
# IMAGE + DESCRIPTION
# ==================================================

col1,col2 = st.columns([1,2])

with col1:

    image = Image.open(
        fish_images[fish_type]
    )

    st.image(
        image,
        caption=fish_type,
        use_container_width=True
    )

with col2:

    st.subheader(
        f"{fish_type} Market Forecast"
    )

    st.info(
        "Enter latest weather and market conditions to forecast the expected fish market price."
    )

# ==================================================
# WEATHER
# ==================================================

st.subheader("🌦 Weather Conditions")

w1,w2,w3 = st.columns(3)

with w1:

    temperature = st.number_input(
        "Temperature (°C)",
        value=32.0
    )

with w2:

    humidity = st.number_input(
        "Humidity (%)",
        value=75
    )

with w3:

    rainfall = st.number_input(
        "Rainfall (mm)",
        value=10.0
    )

# ==================================================
# MARKET FACTORS
# ==================================================

st.subheader("📈 Market Factors")

m1,m2,m3 = st.columns(3)

with m1:

    festival = st.selectbox(
        "Festival",
        [0,1]
    )

with m2:

    weekend = st.selectbox(
        "Weekend",
        [0,1]
    )

with m3:

    demand_index = st.slider(
        "Demand Index",
        0,
        100,
        60
    )

# ==================================================
# PRICE HISTORY
# ==================================================

st.subheader("💰 Historical Price Information")

p1,p2,p3 = st.columns(3)

with p1:

    price_lag_1 = st.number_input(
        "₹ Yesterday Price",
        value=500.0
    )

with p2:

    price_lag_7 = st.number_input(
        "₹ Price 7 Days Ago",
        value=495.0
    )

with p3:

    price_lag_30 = st.number_input(
        "₹ Price 30 Days Ago",
        value=490.0
    )

p4,p5,p6 = st.columns(3)

with p4:

    rolling_mean_7 = st.number_input(
        "₹ 7 Day Average",
        value=498.0
    )

with p5:

    rolling_mean_30 = st.number_input(
        "₹ 30 Day Average",
        value=492.0
    )

with p6:

    rolling_std_7 = st.number_input(
        "7 Day Volatility",
        value=10.0
    )

price_change = st.number_input(
    "Price Change %",
    value=0.01
)

# ==================================================
# ENCODINGS
# ==================================================

fish_mapping = {
    "Tuna":0,
    "Seer Fish":1,
    "Sardine":2,
    "Prawn":3,
    "Crab":4
}

market_mapping = {
    "Madurai":0,
    "Chennai":1,
    "Thoothukudi":2,
    "Nagapattinam":3
}

# ==================================================
# PREDICTION BUTTON
# ==================================================

if st.button(
    "🚀 Predict Market Price"
):

    payload = {

        "Temperature":temperature,
        "Humidity":humidity,
        "Rainfall":rainfall,

        "Festival":festival,
        "Weekend":weekend,

        "DemandIndex":demand_index,

        "Month":6,
        "Year":2025,
        "Quarter":2,

        "DayOfWeek":5,
        "DayOfYear":180,

        "Price_Lag_1":price_lag_1,
        "Price_Lag_7":price_lag_7,
        "Price_Lag_30":price_lag_30,

        "Rolling_Mean_7":rolling_mean_7,
        "Rolling_Mean_30":rolling_mean_30,
        "Rolling_STD_7":rolling_std_7,

        "Price_Change":price_change,

        "FishType_Encoded":
        fish_mapping[fish_type],

        "Market_Encoded":
        market_mapping[market]
    }

    response = requests.post(
        "http://127.0.0.1:8000/predict",
        json=payload
    )

    result = response.json()

    st.markdown(
        f"""
        <div class='prediction-card'>

        <h2>
        Predicted Market Price
        </h2>

        <h1>
        ₹ {result['Predicted_Price']}
        </h1>

        <h4>
        Per Kilogram
        </h4>

        </div>
        """,
        unsafe_allow_html=True
    )

    st.success(
        "Forecast generated successfully using XGBoost."
    )

st.caption(
    "Powered by FastAPI + XGBoost + Streamlit"
)