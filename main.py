import streamlit as st

st.set_page_config(
    page_title="F1 Telemetry Dashboard",
    page_icon="🏎️",
    layout="wide",
)


pages = {
    "Overview": [
        st.Page("pages/home.py", title="Home", icon="🏠", default=True),
        st.Page("pages/season_overview.py", title="Season Overview", icon="📅"),
        st.Page("pages/event_explorer.py", title="Event Explorer", icon="🗓️"),
    ],
    "Race": [
        st.Page("pages/race_results.py", title="Race Results", icon="🏆"),
        st.Page("pages/race_replay.py", title="Race Replay", icon="🔁"),
        st.Page("pages/strategy.py", title="Strategy & Tyres", icon="🛞"),
        st.Page("pages/weather_race_control.py", title="Weather & Race Control", icon="🌦️"),
    ],
    "Analysis": [
        st.Page("pages/telemetry_explorer.py", title="Telemetry Explorer", icon="📈"),
        st.Page("pages/driver_comparison.py", title="Driver Comparison", icon="⚔️"),
    ],
    "Reference": [
        st.Page("pages/driver_profiles.py", title="Driver Profiles", icon="👤"),
        st.Page("pages/team_analysis.py", title="Team Analysis", icon="🏁"),
        st.Page("pages/circuit_explorer.py", title="Circuit Explorer", icon="🗺️"),
    ],
}

navigation = st.navigation(pages, position="top")

navigation.run()