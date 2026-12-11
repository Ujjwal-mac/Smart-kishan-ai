import requests
import streamlit as st
import pandas as pd
import joblib
from datetime import datetime
import sqlite3
import mysql.connector
import bcrypt
from admin import show_admin_dashboard
from chatbot import show_chatbot
from landing import show_landing_page

from pathlib import Path
import re

# Local folder for downloaded crop images
CROP_IMAGE_DIR = Path("assets") / "crops"
CROP_IMAGE_DIR.mkdir(parents=True, exist_ok=True)





CROP_SEARCH_TERMS = {
    "apple": "apple fruit on tree",
    "banana": "banana bunch on banana plant",
    "blackgram": "black gram urad bean seeds",
    "chickpea": "chickpeas garbanzo beans",
    "coconut": "coconuts on coconut palm",
    "coffee": "coffee cherries on plant",
    "kidneybeans": "red kidney beans",
    "maize": "corn maize crop field",
    "mango": "mango fruit on tree",
    "orange": "fresh oranges on tree",
    "papaya": "papaya fruit on tree",
    "pigeonpeas": "pigeon peas pods",
    "potato": "potato tubers",
    "rice": "rice paddy field",
    "tomato": "tomatoes on tomato plant",
    "watermelon": "watermelon fruit",
    "wheat": "golden wheat field",
}



@st.cache_data(ttl=86400)
def search_crop_image(crop_name):
    api_key = st.secrets.get("PIXABAY_API_KEY", "")

    if not api_key:
        return None

    try:
        response = requests.get(
            "https://pixabay.com/api/",
            params={
                "key": api_key,
                "q": CROP_SEARCH_TERMS.get(
    crop_name.lower(),
    f"{crop_name} crop plant"
),
                "image_type": "photo",
                "safesearch": "true",
                "per_page": 3,
            },
            timeout=15,
        )

        if response.status_code == 429:
            return None

        response.raise_for_status()
        hits = response.json().get("hits", [])

        if hits:
            return hits[0].get("webformatURL")

    except (requests.RequestException, ValueError):
        return None

    return None


def get_crop_image_url(crop_name):
    safe_name = re.sub(
        r"[^a-z0-9]+", "_", crop_name.lower()
    ).strip("_")

    image_path = CROP_IMAGE_DIR / f"{safe_name}.jpg"
    # Reuse an image already downloaded
    if image_path.exists() and image_path.stat().st_size > 0:
        return str(image_path)

    image_url = search_crop_image(crop_name)

    if not image_url:
        return None

    try:
        response = requests.get(image_url, timeout=20)
        response.raise_for_status()

        if not response.headers.get(
            "Content-Type", ""
        ).startswith("image/"):
            return None

        image_path.write_bytes(response.content)
        return str(image_path)

    except (requests.RequestException, OSError):
        return None

      

st.set_page_config(
    
    page_title="SmartKisan",
    page_icon="🌾",
    layout="wide"
)


def hash_password(password):
    return bcrypt.hashpw(
        password.encode("utf-8"),
        bcrypt.gensalt()
    ).decode("utf-8")


def verify_password(password, password_hash):
    try:
        return bcrypt.checkpw(
            password.encode("utf-8"),
            password_hash.encode("utf-8")
        )
    except (ValueError, TypeError):
        return False





def get_mysql_connection():
    return mysql.connector.connect(
        host=st.secrets["MYSQL_HOST"],
        port=int(st.secrets["MYSQL_PORT"]),
        user=st.secrets["MYSQL_USER"],
        password=st.secrets["MYSQL_PASSWORD"],
        database=st.secrets["MYSQL_DATABASE"],
        connection_timeout=10
    )

try:
    conn = get_mysql_connection()
    if conn.is_connected():
        st.sidebar.success("MySQL Connected")
except Exception as e:
    st.sidebar.error("MySQL connection failed")
    st.sidebar.code(str(e))




# Premium SmartKisan Theme
st.markdown("""
<style>
:root {
    --forest: #073b2a;
    --leaf: #16834a;
    --page: #f5f8f5;
    --border: #dce9df;
    --text: #173d2c;
    --muted: #708579;
}

.stApp {
    background: var(--page);
    color: var(--text);
}

[data-testid="stHeader"] {
    background: rgba(245, 248, 245, 0.92);
}

h1, h2, h3 {
    color: var(--forest) !important;
    letter-spacing: -0.5px;
}

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #e5f3e7, #f5f8f5);
    border-right: 1px solid var(--border);
}

[data-testid="stSidebar"] * {
    color: var(--forest);
}

[data-testid="stMetric"] {
    background: white;
    border: 1px solid var(--border);
    border-radius: 18px;
    padding: 20px 18px;
    box-shadow: 0 5px 18px rgba(7, 59, 42, 0.05);
}

[data-testid="stMetricLabel"] {
    color: var(--muted) !important;
}

[data-testid="stMetricValue"] {
    color: var(--forest) !important;
    font-weight: 750;
}

.stButton > button,
.stDownloadButton > button {
    border-radius: 11px;
    min-height: 44px;
    font-weight: 650;
    transition: all 0.2s ease;
}

.stButton > button[kind="primary"] {
    background: var(--leaf);
    border: 1px solid var(--leaf);
    color: white;
}

.stButton > button:hover,
.stDownloadButton > button:hover {
    border-color: var(--forest);
    transform: translateY(-1px);
}

[data-testid="stAlert"] {
    border-radius: 13px;
}

[data-testid="stDataFrame"] {
    border: 1px solid var(--border);
    border-radius: 13px;
    overflow: hidden;
}

div[data-baseweb="input"] > div,
div[data-baseweb="select"] > div {
    border-radius: 10px;
}

hr {
    border-color: var(--border);
}

@media (max-width: 768px) {
    [data-testid="stMetric"] {
        padding: 14px 10px;
    }
    h1 {
        font-size: 1.8rem !important;
    }
}
</style>
""", unsafe_allow_html=True)



# Load trained model
@st.cache_resource
def load_model():
    return joblib.load("random_forest.pkl")


model = load_model()






# Login and Registration pages

if "logged_in" not in st.session_state:
    st.session_state["logged_in"] = False

if "auth_page" not in st.session_state:
    st.session_state["auth_page"] = "Login"
    
if not st.session_state.logged_in:
    st.title("🌾 SmartKisan")
    st.subheader("Welcome to SmartKisan")

    auth_choice = st.radio(
        "Choose an option",
        ["Login", "Register"],
        horizontal=True,
        key="auth_choice"
    )

    if auth_choice == "Register":
        with st.form("register_form"):
            username = st.text_input("Username")
            email = st.text_input("Email")
            password = st.text_input("Password", type="password")
            confirm_password = st.text_input(
                "Confirm password", type="password"
            )
            submitted = st.form_submit_button(
                "Create Account", use_container_width=True
            )

        if submitted:
            username = username.strip()
            email = email.strip().lower()

            if not username or not email or not password:
                st.error("Please fill in all fields.")
            elif password != confirm_password:
                st.error("Passwords do not match.")
            elif len(password) < 8:
                st.error("Password must be at least 8 characters.")
            else:
                conn = None
                cursor = None
                try:
                    conn = get_mysql_connection()
                    cursor = conn.cursor()
                    cursor.execute(
                        "SELECT id FROM users WHERE username = %s OR email = %s",
                        (username, email)
                    )
                    if cursor.fetchone():
                        st.error("Username or email already exists.")
                    else:
                        password_hash = hash_password(password)
                        cursor.execute(
                            """
                            INSERT INTO users
                                (username, email, password_hash, role)
                            VALUES (%s, %s, %s, 'user')
                            """,
                            (username, email, password_hash)
                        )
                        conn.commit()
                        st.success("Account created! Select Login to sign in.")
                except Exception as e:
                    st.error(f"Registration failed: {e}")
                finally:
                    if cursor:
                        cursor.close()
                    if conn and conn.is_connected():
                        conn.close()

    else:
        with st.form("login_form"):
            login_name = st.text_input("Username or email")
            login_password = st.text_input("Password", type="password")
            submitted = st.form_submit_button(
                "Login", use_container_width=True
            )

        if submitted:
            conn = None
            cursor = None
            try:
                conn = get_mysql_connection()
                cursor = conn.cursor(dictionary=True)
                cursor.execute(
                    """
                    SELECT id, username, email, password_hash, role
                    FROM users
                    WHERE username = %s OR email = %s
                    LIMIT 1
                    """,
                    (login_name.strip(), login_name.strip().lower())
                )
                account = cursor.fetchone()

                if account and verify_password(
                    login_password, account["password_hash"]
                ):
                    st.session_state.logged_in = True
                    st.session_state.username = account["username"]
                    st.session_state.user_id = account["id"]
                    st.session_state.user_role = account["role"]
                    st.success("Login successful!")
                    st.rerun()
                else:
                    st.error("Incorrect username/email or password.")
            except Exception as e:
                st.error(f"Login failed: {type(e).__name__}: {e}")
            finally:
                if cursor:
                    cursor.close()
                if conn and conn.is_connected():
                    conn.close()

    st.stop()


# Authentication state
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "auth_page" not in st.session_state:
    st.session_state.auth_page = "Login"

def hash_password(password):
    return bcrypt.hashpw(
        password.encode("utf-8"),
        bcrypt.gensalt()
    ).decode("utf-8")

def verify_password(password, password_hash):
    try:
        return bcrypt.checkpw(
            password.encode("utf-8"),
            password_hash.encode("utf-8")
        )
    except (ValueError, TypeError):
        return False



# Sidebar navigation

pages = [
    "Dashboard",
    "Predict Crop",
    "Crop Information",
    "My History",
    "Weather Info",
    "Settings"
]

# Admin-only menu
if st.session_state.get("user_role") == "admin":
    pages.append("Admin Dashboard")

if "page" not in st.session_state:
    st.session_state.page = "Dashboard"

# Prevent invalid page selection
if st.session_state.page not in pages:
    st.session_state.page = "Dashboard"

with st.sidebar:
    st.markdown("## 🌾 SmartKisan")
    st.caption("AI Crop Recommendation")

    # Logout Button
    if st.button("🚪 Logout", use_container_width=True):
        for key in [
            "logged_in",
            "username",
            "user_id",
            "user_role",
            "page"
        ]:
            st.session_state.pop(key, None)

        st.rerun()

    st.divider()



    selected_page = st.radio(
        "MAIN MENU",
        pages,
        index=pages.index(st.session_state.page)
    )

    st.session_state.page = selected_page

    st.divider()
    st.caption("Smart Farming • Better Future")




# Floating SmartKisan AI Chatbot
show_chatbot()



# Dashboard
if st.session_state.page == "Dashboard":
    st.markdown("""
    <div style="
        background: linear-gradient(120deg, #063b2b, #117447);
        padding: 30px;
        border-radius: 18px;
        color: white;
        margin-bottom: 24px;
    ">
        <p style="margin:0; color:#b8eacb;">
            SMART FARMING • AI POWERED
        </p>
        <h1 style="color:white; margin:10px 0;">
            Welcome to SmartKisan 🌾
        </h1>
        <p style="color:#e0f5e7; margin:0;">
            Find suitable crops using soil and weather data.
        </p>
    </div>
    """, unsafe_allow_html=True)

    history = st.session_state.get("history", [])
    weather_data = st.session_state.get("weather_data", [])

    total_predictions = len(history)
    unique_crops = len(set(item["Crop"] for item in history))
    latest_crop = history[-1]["Crop"] if history else "—"

    st.markdown("### 📊 Your Farming Overview")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("🌱 Supported Crops", len(model.classes_))

    with col2:
        st.metric("🔮 Total Predictions", total_predictions)

    with col3:
        st.metric("🌾 Different Crops", unique_crops)

    st.markdown("""
    <style>
    [data-testid="stMetric"] {
        background: white;
        border: 1px solid #d9e9dc;
        border-radius: 15px;
        padding: 18px;
        box-shadow: 0 3px 12px rgba(20, 70, 40, 0.05);
    }
    </style>
    """, unsafe_allow_html=True)

    st.divider()

    st.markdown("### 🚀 Quick Actions")
    st.write("Choose what you want to do next.")

    col1, col2 = st.columns(2)

    with col1:
        with st.container(border=True):
            st.markdown("#### 🌿 Predict a Crop")
            st.write(
                "Enter soil nutrients and weather conditions "
                "to get an AI crop recommendation."
            )

            if st.button(
                "Open Crop Prediction →",
                key="dashboard_predict",
                use_container_width=True
            ):
                st.session_state.page = "Predict Crop"
                st.rerun()

    with col2:
        with st.container(border=True):
            st.markdown("#### 🌤️ Live Weather")
            st.write(
                "Check current temperature, humidity, rainfall "
                "and wind speed for your city."
            )

            if st.button(
                "Check Weather →",
                key="dashboard_weather",
                use_container_width=True
            ):
                st.session_state.page = "Weather Info"
                st.rerun()

    st.divider()

    st.markdown("### 🌦️ Latest Weather")

    if weather_data:
        st.success(f"Weather loaded for {weather_data['city']}")

        w1, w2, w3 = st.columns(3)
        w1.metric(
            "Temperature",
            f"{weather_data['temperature']:.1f} °C"
        )
        w2.metric(
            "Humidity",
            f"{weather_data['humidity']:.0f}%"
        )
        w3.metric(
            "Current Rainfall",
            f"{weather_data['rainfall']:.1f} mm"
        )
    else:
        st.info(
            "No weather data loaded yet. Open Weather Info to get started."
        )

    st.divider()

    st.markdown("### 🌱 Latest Recommendation")

    if history:
        st.success(f"Your latest recommended crop is {latest_crop}.")

        if st.button(
            "View My Prediction History →",
            use_container_width=True
        ):
            st.session_state.page = "My History"
            st.rerun()
    else:
        st.write(
            "Your crop recommendations will appear here after your first prediction."
        )


# Crop prediction,


elif st.session_state.page == "Predict Crop":
    st.title("🌱 Predict the Best Crop")
    st.write("Enter soil nutrients and weather conditions.")

    weather_data = st.session_state.get("weather_data", {})

    if weather_data:
        st.success(
            f"Live weather available for {weather_data['city']}"
        )

        if st.button("🌤️ Use Live Weather", use_container_width=True):
            st.session_state["use_live_weather"] = True
            st.rerun()
    else:
        st.info(
            "First visit Weather Info and click Get Live Weather "
            "to load your city's weather."
        )

    use_live = st.session_state.get("use_live_weather", False)

    left, right = st.columns(2)

    with left:
        st.subheader("🌱 Soil Nutrients")
        nitrogen = st.number_input("Nitrogen (N)", 0.0, 200.0, 90.0)
        phosphorus = st.number_input("Phosphorus (P)", 0.0, 200.0, 42.0)
        potassium = st.number_input("Potassium (K)", 0.0, 200.0, 43.0)
        ph = st.number_input("Soil pH", 0.0, 14.0, 6.5)


    with right:
        st.subheader("🌤️ Weather Conditions")

        default_temp = (
            float(weather_data["temperature"])
            if use_live and weather_data else 25.0
        )
        default_humidity = (
            float(weather_data["humidity"])
            if use_live and weather_data else 80.0
        )
        default_rainfall = (
            float(weather_data["rainfall"])
            if use_live and weather_data else 200.0
        )

        temperature = st.number_input(
            "Temperature (°C)", -10.0, 60.0,
            value=default_temp, key=f"temperature_{use_live}"
        )
        humidity = st.number_input(
            "Humidity (%)", 0.0, 100.0,
            value=default_humidity, key=f"humidity_{use_live}"
        )
        rainfall = st.number_input(
            "Rainfall (mm)", 0.0, 5000.0,
            value=default_rainfall, key=f"rainfall_{use_live}"
        )

        if use_live and weather_data:
            st.caption(f"Weather loaded for {weather_data['city']}.")
            st.warning(
                "Current rainfall is not seasonal rainfall. "
                "Check local farming conditions before using the result."
            )

    if st.button("🌿 Predict Best Crop", use_container_width=True):
        input_data = pd.DataFrame([{
            "N": nitrogen,
            "P": phosphorus,
            "K": potassium,
            "temperature": temperature,
            "humidity": humidity,
            "ph": ph,
            "rainfall": rainfall
        }])
        
        prediction = model.predict(input_data)[0]

        try:
            conn = get_mysql_connection()
            cursor = conn.cursor()
            cursor.execute(
                """
                INSERT INTO predictions (
                    username, nitrogen, phosphorus, potassium,
                    temperature, humidity, ph, rainfall, predicted_crop
                ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
                """,
                (
                    str(st.session_state.get("username", "guest")),
                    float(nitrogen),
                    float(phosphorus),
                    float(potassium),
                    float(temperature),
                    float(humidity),
                    float(ph),
                    float(rainfall),
                    str(prediction)
                )
            )
            conn.commit()
            cursor.close()
        except Exception as e:
            st.warning(f"Prediction save failed: {e}")

        
        

        
        

        st.divider()

        st.success("Prediction completed!")

        with st.container(border=True):
            st.caption("🌿 SMARTKISAN AI RECOMMENDATION")
            st.title(f"🌾 {prediction.title()}")

                # Recommended crop image
        crop_image = get_crop_image_url(str(prediction))
        if crop_image:
            st.image(
                crop_image,
                caption=f"{str(prediction).title()} crop",
                width=350
            )        
        
            st.write("### Input Summary")

            col1, col2, col3 = st.columns(3)
            col1.metric("Nitrogen (N)", f"{nitrogen:.1f}")
            col2.metric("Phosphorus (P)", f"{phosphorus:.1f}")
            col3.metric("Potassium (K)", f"{potassium:.1f}")

            col4, col5, col6, col7 = st.columns(4)
            col4.metric("Temperature", f"{temperature:.1f} °C")
            col5.metric("Humidity", f"{humidity:.1f}%")
            col6.metric("Soil pH", f"{ph:.1f}")
            col7.metric("Rainfall", f"{rainfall:.1f} mm")

            st.info(
                "This recommendation is based on the trained dataset. "
                "Actual suitability depends on local conditions and farming practices."
            )

        if "history" not in st.session_state:
            st.session_state.history = []

        st.session_state.history.append({
            "Date & Time": datetime.now().strftime("%d-%m-%Y %I:%M %p"),
            "Crop": prediction.title(),
            "N": nitrogen,
            "P": phosphorus,
            "K": potassium,
            "Temperature": temperature,
            "Humidity": humidity,
            "pH": ph,
            "Rainfall": rainfall
        })





# Crop information
elif st.session_state.page == "Crop Information":
    st.title("🌿 Crop Explorer")
    st.write(
        "Explore the crops supported by your SmartKisan AI model."
    )

    crops = sorted(model.classes_)

    st.subheader("📊 Crop Dataset Overview")
    col1, col2 = st.columns(2)
    col1.metric("Supported Crops", len(crops))
    col2.metric("Dataset Records", "2,200")

    st.divider()

    search = st.text_input(
        "🔍 Search for a crop",
        placeholder="Try rice, maize, mango..."
    )

    filtered_crops = [
        crop for crop in crops
        if search.strip().lower() in crop.lower()
    ]

    st.write(f"Showing {len(filtered_crops)} crop(s)")

    if filtered_crops:
        for start in range(0, len(filtered_crops), 3):
            cols = st.columns(3)

            for col, crop in zip(
                cols, filtered_crops[start:start + 3]
            ):
                with col:
                    with st.container(border=True):
                        st.markdown("### 🌱 " + crop.title())

                        # Load crop image from Pixabay API
                        image_url = get_crop_image_url(crop)

                        if image_url:
                            st.image(
                                image_url,
                                use_container_width=True
                            )
                        else:
                            st.caption("🌱 Image unavailable")

                        st.caption("Available in AI model")

                        if st.button(
                            "View Details",
                            key="crop_details_" + crop,
                            use_container_width=True
                        ):
                            st.session_state[
                                "selected_crop_info"
                            ] = crop

    else:
        st.warning(
            "No matching crop found. Try a different name."
        )

    selected_crop = st.session_state.get("selected_crop_info")

    if selected_crop in crops:
        st.divider()

        st.subheader("🌾 Crop Details")
        st.markdown(f"# {selected_crop.title()}")

        # Show image in details section too
        detail_image = get_crop_image_url(selected_crop)

        if detail_image:
            st.image(detail_image, width=400)

        st.success(
            f"{selected_crop.title()} is one of the crops "
            "supported by the SmartKisan recommendation model."
        )

        st.write("### About this recommendation")
        st.write(
            "The AI model recommends this crop based on the "
            "soil nutrient and weather values entered on the "
            "Predict Crop page."
        )

        st.info(
            "The model does not currently provide verified "
            "crop-specific planting seasons, irrigation schedules "
            "or fertilizer instructions. Confirm these with a "
            "local agricultural expert before farming."
        )

        if st.button("Clear Selected Crop"):
            del st.session_state["selected_crop_info"]
            st.rerun()





# Prediction history
elif st.session_state.page == "My History":
    st.title("📋 Prediction History")
    st.write("Review your saved crop recommendations.")

    try:
        conn = get_mysql_connection()
        cursor = conn.cursor(dictionary=True)

        # Temporary guest history; user-specific filtering comes next
        cursor.execute("""
            SELECT id, username, nitrogen, phosphorus, potassium,
                   temperature, humidity, ph, rainfall,
                   predicted_crop, created_at
            FROM predictions
            ORDER BY id DESC
        """)
        rows = cursor.fetchall()
        cursor.close()

        if rows:
            history_df = pd.DataFrame(rows)
            history_df = history_df.rename(columns={
                "predicted_crop": "Crop",
                "created_at": "Date & Time",
                "username": "Username",
                "nitrogen": "Nitrogen",
                "phosphorus": "Phosphorus",
                "potassium": "Potassium",
                "temperature": "Temperature",
                "humidity": "Humidity",
                "ph": "Soil pH",
                "rainfall": "Rainfall"
            })

            col1, col2, col3 = st.columns(3)
            col1.metric("Total Predictions", len(history_df))
            col2.metric("Different Crops", history_df["Crop"].nunique())
            col3.metric("Latest Crop", str(history_df.iloc[0]["Crop"]).title())

            st.divider()
            st.subheader("🌱 Saved Predictions")
            st.dataframe(
                history_df,
                use_container_width=True,
                hide_index=True
            )

            csv_data = history_df.to_csv(index=False).encode("utf-8")
            st.download_button(
                "⬇️ Download History as CSV",
                data=csv_data,
                file_name="smartkisan_history.csv",
                mime="text/csv",
                use_container_width=True
            )
        else:
            st.info("No predictions saved in the database yet.")

    except Exception as e:
        st.error(f"Could not load prediction history: {e}")



# Weather information




elif st.session_state.page == "Weather Info":
    st.title("🌤️ SmartKisan Weather")
    st.write("Check live weather conditions for your city.")

    city = st.text_input(
        "📍 Enter City Name",
        value="Kolkata",
        placeholder="e.g. Haldia, Digha, Kolkata"
    )

    if st.button("Get Live Weather", use_container_width=True):
        api_key = st.secrets.get("WEATHERAPI_KEY", "")

        if not api_key:
            st.error("API key missing. Check .streamlit/secrets.toml")

        elif not city.strip():
            st.warning("Please enter a city name.")

        else:
            try:
                response = requests.get(
                    "https://api.weatherapi.com/v1/current.json",
                    params={
                        "key": api_key,
                        "q": city.strip(),
                        "aqi": "yes"
                    },
                    timeout=15
                )

                if response.status_code == 200:
                    data = response.json()
                    location = data["location"]
                    current = data["current"]

                    st.session_state["weather_data"] = {
                        "temperature": current["temp_c"],
                        "humidity": current["humidity"],
                        "rainfall": current["precip_mm"],
                        "city": location["name"]
                    }

                    st.success(
                        f"Weather for {location['name']}, "
                        f"{location['country']}"
                    )

                    st.subheader("🌍 Current Weather")
                    st.markdown(f"# 🌡️ {current['temp_c']} °C")
                    st.write(
                        f"**Condition:** "
                        f"{current['condition']['text']}"
                    )

                    col1, col2, col3 = st.columns(3)

                    col1.metric(
                        "Feels Like",
                        f"{current['feelslike_c']} °C"
                    )
                    col2.metric(
                        "Humidity",
                        f"{current['humidity']}%"
                    )
                    col3.metric(
                        "Wind Speed",
                        f"{current['wind_kph']} km/h"
                    )

                    st.metric(
                        "Current Rainfall",
                        f"{current['precip_mm']} mm"
                    )

                    st.caption(
                        f"Last updated: {current['last_updated']}"
                    )

                    st.info(
                        "Weather data saved. Next, use it for "
                        "crop prediction."
                    )

                else:
                    try:
                        error_message = response.json()[
                            "error"
                        ]["message"]
                    except (ValueError, KeyError):
                        error_message = "Could not fetch weather data."

                    st.error(f"Weather API Error: {error_message}")

            except requests.RequestException:
                st.error(
                    "Connection failed. Check your internet connection."
                )



# Settings
elif st.session_state.page == "Settings":
    st.title("⚙️ Settings")
    st.write("SmartKisan application settings")

    st.selectbox("Display Theme", ["Light Green"])
    st.caption("More settings will be added later.")

# Admin Dashboard
elif st.session_state.page == "Admin Dashboard":
    if (
        st.session_state.get("logged_in")
        and st.session_state.get("user_role") == "admin"
    ):
        show_admin_dashboard()
    else:
        st.error("Access Denied! Admin only.")

