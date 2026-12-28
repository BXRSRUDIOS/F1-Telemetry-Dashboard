import streamlit as st
from data import getEvents, getSessions, getLaps


st.title("Event Explorer")
st.write("Browse Grand Prix events and their practice, qualifying, sprint, and race sessions.")
st.info("Event and session browsing will be added here.")

# Start with seasons you've confirmed work with tif1; expand this list later.
seasons = list(range(2024, 2017, -1))
season = st.selectbox("Season", seasons)

events = getEvents(season)
event_names = events["EventName"].dropna().unique().tolist()

if not event_names:
    st.warning("No events found for this season.")
    st.stop()

event = st.selectbox("Grand Prix", event_names)

sessions = getSessions(season, event)

if not sessions:
    st.warning("No sessions found for this event.")
    st.stop()

session = st.selectbox("Session", sessions)
