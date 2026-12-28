import streamlit as st
from data import getEvents, getSessions


def render_data_selector():
    st.sidebar.subheader("Choose a session")

    # Seasons 2018-2026 are only ones that TIF1 has all data for
    season = st.sidebar.selectbox(
        "Season",
        list(range(2026, 2017, -1)),
        key="selected_season",
    )

    events = getEvents(season)
    event_names = events["EventName"].dropna().unique().tolist()

    if not event_names:
        st.sidebar.warning("No events found for this season.")
        return

    event = st.sidebar.selectbox(
        "Grand Prix",
        event_names,
        key="selected_event",
    )

    sessions = getSessions(season, event)

    if not sessions:
        st.sidebar.warning("No sessions found for this event.")
        return

    st.sidebar.selectbox(
        "Session",
        sessions,
        key="selected_session",
    )