import streamlit as st
import tif1

@st.cache_data(ttl=3600) # Remembers data for up to 1h so it doesn't need to keep being retained
def getEvents(season):
    return tif1.get_events(season)

@st.cache_data(ttl=3600)
def getSessions(season, event):
    return tif1.get_sessions(season, event)

@st.cache_data(ttl=3600)
def getLaps(season, event, session):
    return tif1.get_session(season, event, session).laps

@st.cache_data(ttl=3600)
def getDriverStandings(season):
    return tif1.get_driver_standings(season)

@st.cache_data(ttl=3600)
def getConstructorStandings(season):
    return tif1.get_constructor_standings(season)

def getTrackChart(season, event, session, chart_type):
    if chart_type == "Speed":
        return tif1.plot_track_speed_map(season, event, session)
    if chart_type == "Throttle":
        return tif1.plot_track_throttle_map(season, event, session)
    if chart_type == "Braking":
        return tif1.plot_track_brake_zones(season, event, session)
    if chart_type == "Acceleration":
        return tif1.plot_track_acceleration_map(season, event, session)
    if chart_type == "Gear shifts":
        return tif1.plot_gear_shifts(season, event, session)
    raise ValueError(f"Unknown track chart type: {chart_type}")

@st.cache_data(ttl=3600)
def getSessionDriverOptions(season, event, session):
    session_data = tif1.get_session(season, event, session)
    session_data.load(telemetry=False, laps=True, weather=False, messages=False)
    drivers_with_laps = set(session_data.laps["Driver"].dropna())
    return [
        driver
        for driver in session_data.results["Abbreviation"].dropna().tolist()
        if driver in drivers_with_laps
    ]

@st.cache_data(ttl=3600)
def getDriverSpeedTraces(season, event, session, drivers):
    session_data = tif1.get_session(season, event, session)
    session_data.load(telemetry=True, laps=True, weather=False, messages=False)
    return {
        driver: session_data.laps.pick_driver(driver).pick_fastest().get_car_data()[
            ["Distance", "Speed"]
        ]
        for driver in drivers
    }