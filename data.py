import pandas as pd
import streamlit as st
import tif1

@st.cache_data(ttl=3600) # Remembers data for up to 1h so it doesn't need to keep being retained
def getEvents(season):
    return tif1.get_events(season)

@st.cache_data(ttl=3600) # Remembers data for up to 1h so it doesn't need to keep being retained
def getSessions(season, event):
    return tif1.get_sessions(season, event)

@st.cache_data(ttl=3600) # Remembers data for up to 1h so it doesn't need to keep being retained
def getLaps(season, event, session):
    return tif1.get_session(season, event, session).laps