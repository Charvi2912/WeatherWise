import streamlit as st
import pandas as pd
import joblib

# Page configuration
st.set_page_config(
    page_title="WeatherWise | Rainfall Prediction",
    page_icon="🌦️",
    layout="wide"
)

# Load trained model
@st.cache_resource
def load_model():
    return joblib.load("rainfall_model_optimized.pkl")
    

model = load_model()

# Custom CSS
# Custom CSS
st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

.stApp {
    background: linear-gradient(135deg, #07111f, #102b4c, #153e63);
    font-family: 'Inter', sans-serif;
    color: #ffffff;
}

/* Main content */
.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1250px;
}

/* Main headings */
h1 {
    font-size: 48px !important;
    font-weight: 800 !important;
    letter-spacing: -1.5px;
    color: #ffffff !important;
}

h2, h3 {
    color: #f1f5f9 !important;
    font-weight: 700 !important;
}

/* Paragraphs */
p, label {
    color: #dbeafe !important;
}

/* Input containers */
div[data-testid="stForm"] {
    background: rgba(255,255,255,0.07);
    border: 1px solid rgba(255,255,255,0.15);
    border-radius: 22px;
    padding: 25px;
    box-shadow: 0 12px 35px rgba(0,0,0,0.2);
    backdrop-filter: blur(15px);
}

/* Input fields */
.stNumberInput input {
    border-radius: 10px !important;
}

div[data-baseweb="select"] > div {
    border-radius: 10px;
}

/* Sliders */
.stSlider [data-baseweb="slider"] {
    padding-top: 10px;
}

/* Buttons */
div.stButton > button,
div[data-testid="stFormSubmitButton"] > button {
    background: linear-gradient(90deg, #38bdf8, #2563eb);
    color: white !important;
    border: none;
    border-radius: 12px;
    padding: 12px 24px;
    font-weight: 700;
    transition: all 0.3s ease;
    width: 100%;
}

div.stButton > button:hover,
div[data-testid="stFormSubmitButton"] > button:hover {
    transform: translateY(-3px);
    box-shadow: 0 8px 25px rgba(56,189,248,0.3);
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #101d32, #172c46);
    border-right: 1px solid rgba(255,255,255,0.1);
}

/* Prediction messages */
div[data-testid="stAlert"] {
    border-radius: 15px;
    border: 1px solid rgba(255,255,255,0.15);
}

/* Horizontal divider */
hr {
    border-color: rgba(255,255,255,0.15);
}

/* Footer */
footer {
    visibility: hidden;
}

</style>
""", unsafe_allow_html=True)

# Header
st.markdown(
    '<div class="main-title">🌦️ WeatherWise</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">AI-Powered Rainfall Prediction System</div>',
    unsafe_allow_html=True
)

st.write("---")

st.markdown("## 🌍 Enter Weather Information")
st.write("Provide weather conditions to predict whether it will rain tomorrow.")

# Input form
with st.form("weather_form"):

    col1, col2, col3 = st.columns(3)

    with col1:
        location = st.selectbox(
            "Location",
            ["Sydney", "Melbourne", "Brisbane", "Perth",
             "Adelaide", "Canberra", "Darwin", "Hobart"]
        )

        min_temp = st.number_input("Minimum Temperature (°C)", value=15.0)

        max_temp = st.number_input("Maximum Temperature (°C)", value=25.0)

        rainfall = st.number_input("Rainfall (mm)", min_value=0.0, value=0.0)

        evaporation = st.number_input("Evaporation", min_value=0.0, value=5.0)

        sunshine = st.number_input("Sunshine (hours)", min_value=0.0, max_value=24.0, value=8.0)

    with col2:
        wind_gust_dir = st.selectbox(
            "Wind Gust Direction",
            ["N", "NNE", "NE", "ENE", "E", "ESE", "SE",
             "SSE", "S", "SSW", "SW", "WSW", "W", "WNW",
             "NW", "NNW"]
        )

        wind_gust_speed = st.number_input("Wind Gust Speed (km/h)", min_value=0.0, value=35.0)

        wind_dir_9am = st.selectbox("Wind Direction 9am", ["N", "NE", "E", "SE", "S", "SW", "W", "NW"])

        wind_dir_3pm = st.selectbox("Wind Direction 3pm", ["N", "NE", "E", "SE", "S", "SW", "W", "NW"])

        wind_speed_9am = st.number_input("Wind Speed 9am", min_value=0.0, value=10.0)

        wind_speed_3pm = st.number_input("Wind Speed 3pm", min_value=0.0, value=15.0)

    with col3:
        humidity_9am = st.slider("Humidity 9am (%)", 0, 100, 70)

        humidity_3pm = st.slider("Humidity 3pm (%)", 0, 100, 50)

        pressure_9am = st.number_input("Pressure 9am (hPa)", value=1015.0)

        pressure_3pm = st.number_input("Pressure 3pm (hPa)", value=1012.0)

        cloud_9am = st.slider("Cloud 9am", 0, 9, 4)

        cloud_3pm = st.slider("Cloud 3pm", 0, 9, 5)

        temp_9am = st.number_input("Temperature 9am (°C)", value=20.0)

        temp_3pm = st.number_input("Temperature 3pm (°C)", value=24.0)

        rain_today = st.selectbox("Rain Today?", ["No", "Yes"])

    submit = st.form_submit_button("🔮 Predict Tomorrow's Rainfall")

# Prediction
if submit:

    input_data = pd.DataFrame([{
        "MinTemp": min_temp,
        "MaxTemp": max_temp,
        "Rainfall": rainfall,
        "Evaporation": evaporation,
        "Sunshine": sunshine,
        "WindGustSpeed": wind_gust_speed,
        "WindSpeed9am": wind_speed_9am,
        "WindSpeed3pm": wind_speed_3pm,
        "Humidity9am": humidity_9am,
        "Humidity3pm": humidity_3pm,
        "Pressure9am": pressure_9am,
        "Pressure3pm": pressure_3pm,
        "Cloud9am": cloud_9am,
        "Cloud3pm": cloud_3pm,
        "Temp9am": temp_9am,
        "Temp3pm": temp_3pm,
        "Location": location,
        "WindGustDir": wind_gust_dir,
        "WindDir9am": wind_dir_9am,
        "WindDir3pm": wind_dir_3pm,
        "RainToday": rain_today
    }])

    prediction = model.predict(input_data)[0]

    st.write("---")
    st.markdown("## 📊 Prediction Result")

    if prediction == "Yes":
        st.error("🌧️ Rain is expected tomorrow!")
        st.write("Carry an umbrella and plan accordingly.")
    else:
        st.success("☀️ No rain is expected tomorrow!")
        st.write("Looks like a relatively dry day ahead.")

    # Prediction probabilities
    probabilities = model.predict_proba(input_data)[0]

    st.write("### Prediction Confidence")

    for label, probability in zip(model.classes_, probabilities):
        st.write(f"{label}: {probability:.2%}")
        st.progress(float(probability))

# Sidebar
with st.sidebar:
    st.title("🌦️ WeatherWise")

    st.write("AI-powered weather forecasting.")

    st.markdown("---")

    st.subheader("About Project")

    st.write(
        "WeatherWise uses a Random Forest Machine Learning "
        "model trained on Australian weather data to predict "
        "whether rainfall will occur tomorrow."
    )

    st.markdown("---")

    st.write("**Algorithm:** Random Forest Classifier")

    st.write("**Dataset:** WeatherAUS")

    st.write("**Test Accuracy:** 85.47%")

    st.markdown("---")

    st.caption("WeatherWise | Machine Learning Project")
