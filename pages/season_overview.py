import matplotlib.pyplot as plt
import streamlit as st
from data import (
    getConstructorStandings,
    getDriverStandings,
    getEvents,
    getSessions,
    getTrackChart,
)

st.title("Season Overview")
st.info("Select a season from the side to view its stats.")
st.warning("Do not select a race or session from the side. This will be selected within this page where relevant.")

# Get season selected from side
season = st.session_state.get("selected_season")
if season is None:
    st.info("Choose a season in the sidebar to see its calendar and standings.")
    st.stop()

events = getEvents(season)

st.subheader(f"{season} Season Calendar")
calendar_columns = [
    "RoundNumber",
    "EventDate",
    "EventName",
    "Country",
    "Location",
    "CircuitName",
]

available_columns = [column for column in calendar_columns if column in events.columns]
calendar = events[available_columns].copy()

if "EventDate" in calendar.columns:
    calendar["EventDate"] = calendar["EventDate"].dt.strftime("%Y-%m-%d")
st.dataframe(calendar, hide_index=True, width="stretch")

st.subheader("Track Maps")
event_names = events["EventName"].dropna().unique().tolist()
if event_names:
    selected_event = st.selectbox(
        "Choose a calendar event",
        event_names,
        key="season_overview_event",
    )
    sessions = getSessions(season, selected_event)
    map_session = (
        "Qualifying"
        if "Qualifying" in sessions
        else "Race"
        if "Race" in sessions
        else None
    )

    if map_session is None:
        st.info("No qualifying or race session is available to draw this event's map.")
    else:
        chart_type = st.selectbox(
            "Track map type",
            ["Speed", "Throttle", "Braking", "Acceleration", "Gear shifts"],
            key="season_overview_track_chart",
        )
        figure, _ = getTrackChart(
            season, selected_event, map_session, chart_type
        )
        st.pyplot(figure)
        plt.close(figure)
        st.caption(f"{chart_type} map using {map_session} data.")
else:
    st.info("No events are available for this season.")

st.subheader(f"{season} Championship Standings")
driver_column, constructor_column = st.columns(2)

with driver_column:
    st.markdown("#### Drivers' Championship")
    driver_standings = getDriverStandings(season)
    st.dataframe(
        driver_standings[["Position", "FullName", "Points", "Wins"]],
        hide_index=True,
        width="stretch",
    )

with constructor_column:
    st.markdown("#### Constructors' Championship")
    constructor_standings = getConstructorStandings(season)
    st.dataframe(
        constructor_standings[["Position", "TeamName", "Points", "Wins"]],
        hide_index=True,
        width="stretch",
    )
