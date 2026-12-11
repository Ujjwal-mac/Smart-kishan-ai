
import streamlit as st


def show_landing_page(model):

    # ==============================
    # LANDING PAGE CUSTOM CSS
    # ==============================

    st.markdown("""
    <style>

    /* Main Background */
    .stApp {
        background: #f5f9f5;
    }

    [data-testid="stHeader"] {
        background: transparent;
    }

    /* Remove top spacing */
    .block-container {
        padding-top: 1.5rem;
        padding-bottom: 2rem;
        max-width: 1250px;
    }

    /* Navigation */
    .landing-navbar {
        display: flex;
        justify-content: space-between;
        align-items: center;
        padding: 12px 5px 25px 5px;
    }

    .landing-logo {
        font-size: 27px;
        font-weight: 850;
        color: #075333;
        letter-spacing: -1px;
    }

    .landing-tag {
        background: #e0f3e6;
        color: #147443;
        padding: 9px 17px;
        border-radius: 30px;
        font-size: 11px;
        font-weight: 800;
        letter-spacing: 1px;
    }

    /* Hero Section */
    .landing-hero {
        position: relative;
        overflow: hidden;
        background:
            radial-gradient(
                circle at 90% 20%,
                rgba(98, 190, 119, 0.35),
                transparent 35%
            ),
            linear-gradient(
                120deg,
                #052f22 0%,
                #075b39 55%,
                #16834d 100%
            );

        padding: 65px 55px;
        border-radius: 28px;
        min-height: 390px;
        box-shadow: 0 15px 40px rgba(5, 65, 37, 0.14);
        margin-bottom: 25px;
    }

    .hero-label {
        display: inline-block;
        color: #b8edc9;
        background: rgba(255,255,255,0.10);
        border: 1px solid rgba(255,255,255,0.13);
        border-radius: 30px;
        padding: 9px 16px;
        font-size: 11px;
        font-weight: 800;
        letter-spacing: 1.5px;
    }

    .hero-title {
        color: white !important;
        font-size: clamp(38px, 5vw, 65px);
        font-weight: 850;
        line-height: 1.12;
        letter-spacing: -2px;
        margin-top: 23px;
        margin-bottom: 15px;
    }

    .hero-title span {
        color: #79e59d;
    }

    .hero-description {
        color: #e0f5e8;
        font-size: 16px;
        line-height: 1.8;
        max-width: 650px;
        margin-bottom: 22px;
    }

    .hero-side {
        background: rgba(255,255,255,0.10);
        border: 1px solid rgba(255,255,255,0.20);
        border-radius: 22px;
        padding: 27px;
        color: white;
        margin-top: 45px;
        backdrop-filter: blur(10px);
    }

    .hero-side h3 {
        color: white !important;
        font-size: 24px;
        line-height: 1.5;
    }

    .hero-side p {
        color: #d5f2df;
        font-size: 13px;
        line-height: 1.7;
    }

    /* Section Titles */
    .section-heading {
        color: #073e29;
        font-size: 30px;
        font-weight: 850;
        letter-spacing: -1px;
        text-align: center;
        margin-top: 48px;
        margin-bottom: 8px;
    }

    .section-description {
        color: #778a7d;
        text-align: center;
        font-size: 14px;
        margin-bottom: 30px;
    }

    /* Feature Cards */
    .feature-card {
        background: white;
        border: 1px solid #e1ece3;
        border-radius: 19px;
        padding: 25px 21px;
        min-height: 185px;
        box-shadow: 0 5px 20px rgba(10, 70, 35, 0.04);
        transition: all 0.25s ease;
    }

    .feature-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 12px 28px rgba(10, 70, 35, 0.09);
        border-color: #a9d9b7;
    }

    .feature-icon {
        font-size: 32px;
        margin-bottom: 15px;
    }

    .feature-card h3 {
        color: #0b5635 !important;
        font-size: 17px;
        font-weight: 800;
    }

    .feature-card p {
        color: #78897e;
        font-size: 13px;
        line-height: 1.7;
    }

    /* Statistics */
    .stat-card {
        background: white;
        border: 1px solid #e1ece3;
        border-radius: 17px;
        padding: 22px 12px;
        text-align: center;
        min-height: 110px;
    }

    .stat-number {
        color: #087344;
        font-size: 27px;
        font-weight: 850;
    }

    .stat-label {
        color: #77877c;
        font-size: 12px;
        margin-top: 5px;
    }

    /* Footer */
    .landing-footer {
        text-align: center;
        color: #829187;
        font-size: 12px;
        padding: 35px 10px 10px 10px;
    }

    /* Buttons */
    .stButton > button {
        min-height: 48px;
        border-radius: 12px;
        font-weight: 750;
        transition: 0.2s ease;
    }

    .stButton > button:hover {
        transform: translateY(-2px);
        border-color: #087344;
    }

    @media(max-width: 768px) {

        .landing-hero {
            padding: 35px 23px;
            border-radius: 20px;
        }

        .hero-title {
            font-size: 39px;
        }

        .hero-side {
            margin-top: 10px;
        }

        .landing-tag {
            font-size: 9px;
        }

        .section-heading {
            font-size: 25px;
        }
    }

    </style>
    """, unsafe_allow_html=True)


    # ==============================
    # NAVIGATION BAR
    # ==============================

    st.markdown("""
    <div class="landing-navbar">

        <div class="landing-logo">
            🌾 SmartKisan
        </div>

        <div class="landing-tag">
            AI POWERED AGRICULTURE
        </div>

    </div>
    """, unsafe_allow_html=True)


    # ==============================
    # HERO SECTION
    # ==============================

    hero_left, hero_right = st.columns(
        [1.8, 1],
        gap="large"
    )

    with hero_left:

        st.markdown("""
        <section class="landing-hero">

            <div class="hero-label">
                🌱 GROW SMARTER. FARM BETTER.
            </div>

            <h1 class="hero-title">
                Smart<span>Kisan</span>
                <br>
                Smart Farming Starts Here.
            </h1>

            <p class="hero-description">
                Discover intelligent crop recommendations
                powered by Artificial Intelligence.
                Analyze soil nutrients and weather conditions
                to make smarter farming decisions.
            </p>

        </section>
        """, unsafe_allow_html=True)

    with hero_right:

        st.markdown("""
        <div class="hero-side">

            <div style="font-size:38px;">
                🌿
            </div>

            <h3>
                Better Data.<br>
                Better Crops.<br>
                Brighter Future.
            </h3>

            <p>
                Technology and agriculture together
                for a smarter and more sustainable future.
            </p>

            <div style="
                color:#9cebb7;
                font-size:12px;
                font-weight:800;
                margin-top:20px;
            ">
                POWERED BY MACHINE LEARNING
            </div>

        </div>
        """, unsafe_allow_html=True)


    # ==============================
    # AUTHENTICATION BUTTONS
    # ==============================

    button_left, button_right, empty = st.columns(
        [1, 1, 2]
    )

    with button_left:

        if st.button(
            "🚀 Get Started",
            type="primary",
            use_container_width=True,
            key="landing_get_started"
        ):

            st.session_state.auth_page = "Register"
            st.rerun()

    with button_right:

        if st.button(
            "🔐 Login",
            use_container_width=True,
            key="landing_login"
        ):

            st.session_state.auth_page = "Login"
            st.rerun()


    # ==============================
    # FEATURES SECTION
    # ==============================

    st.markdown("""
    <div class="section-heading">
        Everything You Need for Smart Farming
    </div>

    <div class="section-description">
        Powerful tools designed to make agricultural decisions easier.
    </div>
    """, unsafe_allow_html=True)


    features = [

        (
            "🌱",
            "AI Crop Prediction",
            "Get intelligent crop recommendations using soil nutrients and machine learning."
        ),

        (
            "🌦️",
            "Weather Analysis",
            "Check weather conditions and use environmental data for better decisions."
        ),

        (
            "🧪",
            "Soil Analysis",
            "Analyze Nitrogen, Phosphorus, Potassium and soil pH values."
        ),

        (
            "📊",
            "Prediction History",
            "Access your previous crop recommendations and prediction records."
        ),

        (
            "🌾",
            "Crop Information",
            "Explore useful information about different supported crops."
        ),

        (
            "🤖",
            "AI Assistant",
            "Get assistance through the integrated SmartKisan AI chatbot."
        )

    ]

    feature_columns = st.columns(3, gap="medium")

    for col, feature in zip(feature_columns, features):

        icon, title, description = feature

        with col:

            st.markdown(f"""
            <div class="feature-card">

                <div class="feature-icon">
                    {icon}
                </div>

                <h3>{title}</h3>

                <p>{description}</p>

            </div>
            """, unsafe_allow_html=True)


    # ==============================
    # STATISTICS SECTION
    # ==============================

    st.markdown("""
    <div class="section-heading">
        Smart Technology. Smarter Agriculture.
    </div>

    <div class="section-description">
        AI-driven tools for informed farming decisions.
    </div>
    """, unsafe_allow_html=True)


    try:
        total_crops = len(model.classes_)
    except (AttributeError, TypeError):
        total_crops = "AI"


    stats = [

        (str(total_crops), "Supported Crop Classes"),

        ("AI / ML", "Intelligent Prediction"),

        ("24/7", "Access Anytime")

    ]

    stat_columns = st.columns(3, gap="medium")

    for col, stat in zip(stat_columns, stats):

        number, label = stat

        with col:

            st.markdown(f"""
            <div class="stat-card">

                <div class="stat-number">
                    {number}
                </div>

                <div class="stat-label">
                    {label}
                </div>

            </div>
            """, unsafe_allow_html=True)


    # ==============================
    # FINAL CTA
    # ==============================

    st.markdown("""
    <div style="
        background:linear-gradient(120deg,#073b2a,#13804a);
        padding:35px 20px;
        border-radius:22px;
        text-align:center;
        margin-top:40px;
    ">

        <h2 style="color:white !important;">
            Ready to Grow Smarter? 🌱
        </h2>

        <p style="color:#d9f3e2;">
            Join SmartKisan and explore AI-powered crop recommendations.
        </p>

    </div>
    """, unsafe_allow_html=True)


    st.markdown("""
    <div class="landing-footer">

        🌾 SmartKisan

        <br><br>

        AI-Driven Crop Recommendation System

        <br><br>

        © 2026 SmartKisan. All Rights Reserved.

        <br>

        Smart Farming • Better Future

    </div>
    """, unsafe_allow_html=True)
