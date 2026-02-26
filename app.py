import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

st.set_page_config(
    page_title="Win Now Roll Out Dashboard",
    page_icon="🏆",
    layout="wide",
)

# --- Sample Data ---

TEAMS = {
    "Team": ["Alpha Squad", "Beta Force", "Gamma Unit", "Delta Crew", "Echo Team"],
    "Wins": [42, 38, 35, 30, 27],
    "Losses": [18, 22, 25, 30, 33],
    "Points For": [2450, 2380, 2200, 2100, 1980],
    "Points Against": [2100, 2200, 2250, 2300, 2400],
    "Streak": [5, 3, -2, -1, 4],
}

WEEKLY_SCORES = {
    "Week": list(range(1, 13)) * 5,
    "Team": sorted(["Alpha Squad", "Beta Force", "Gamma Unit", "Delta Crew", "Echo Team"] * 12),
    "Score": [
        # Alpha Squad
        210, 195, 220, 205, 230, 215, 200, 225, 210, 240, 215, 205,
        # Beta Force
        200, 210, 190, 215, 205, 195, 220, 200, 210, 195, 225, 215,
        # Gamma Unit
        185, 190, 200, 180, 195, 210, 175, 205, 185, 190, 200, 185,
        # Delta Crew
        175, 180, 170, 195, 185, 175, 190, 180, 170, 185, 175, 180,
        # Echo Team
        165, 170, 180, 160, 175, 185, 170, 190, 165, 155, 180, 175,
    ],
}

df_teams = pd.DataFrame(TEAMS)
df_teams["Win%"] = (df_teams["Wins"] / (df_teams["Wins"] + df_teams["Losses"]) * 100).round(1)
df_teams["Point Diff"] = df_teams["Points For"] - df_teams["Points Against"]

df_weekly = pd.DataFrame(WEEKLY_SCORES)

# --- Sidebar ---

st.sidebar.title("Filters")
selected_teams = st.sidebar.multiselect(
    "Select Teams",
    options=df_teams["Team"].tolist(),
    default=df_teams["Team"].tolist(),
)

week_range = st.sidebar.slider("Week Range", 1, 12, (1, 12))

# --- Filter Data ---

mask_teams = df_teams["Team"].isin(selected_teams)
filtered_teams = df_teams[mask_teams]

mask_weekly = df_weekly["Team"].isin(selected_teams) & df_weekly["Week"].between(*week_range)
filtered_weekly = df_weekly[mask_weekly]

# --- Header ---

st.title("Win Now Roll Out Dashboard")
st.markdown("Real-time standings, scoring trends, and performance insights.")

# --- KPI Row ---

col1, col2, col3, col4 = st.columns(4)

if not filtered_teams.empty:
    top_team = filtered_teams.sort_values("Win%", ascending=False).iloc[0]
    col1.metric("Top Team", top_team["Team"], f"{top_team['Win%']}% win rate")
    col2.metric("Highest Scorer", filtered_teams.sort_values("Points For", ascending=False).iloc[0]["Team"])
    col3.metric("Best Streak", filtered_teams.sort_values("Streak", ascending=False).iloc[0]["Team"],
                f"{filtered_teams['Streak'].max()}W")
    col4.metric("Avg Point Diff", f"{filtered_teams['Point Diff'].mean():+.0f}")
else:
    for c in [col1, col2, col3, col4]:
        c.metric("—", "No data")

st.divider()

# --- Standings Table ---

st.subheader("Standings")
st.dataframe(
    filtered_teams[["Team", "Wins", "Losses", "Win%", "Points For", "Points Against", "Point Diff", "Streak"]]
    .sort_values("Win%", ascending=False)
    .reset_index(drop=True),
    use_container_width=True,
    hide_index=True,
)

# --- Charts Row ---

chart_left, chart_right = st.columns(2)

with chart_left:
    st.subheader("Win Percentage")
    fig_bar = px.bar(
        filtered_teams.sort_values("Win%", ascending=True),
        x="Win%",
        y="Team",
        orientation="h",
        color="Win%",
        color_continuous_scale="greens",
    )
    fig_bar.update_layout(showlegend=False, yaxis_title="", xaxis_title="Win %")
    st.plotly_chart(fig_bar, use_container_width=True)

with chart_right:
    st.subheader("Weekly Scoring Trends")
    fig_line = px.line(
        filtered_weekly,
        x="Week",
        y="Score",
        color="Team",
        markers=True,
    )
    fig_line.update_layout(xaxis=dict(dtick=1), yaxis_title="Score")
    st.plotly_chart(fig_line, use_container_width=True)

# --- Point Differential Waterfall ---

st.subheader("Point Differential by Team")
fig_diff = go.Figure(
    go.Bar(
        x=filtered_teams.sort_values("Point Diff", ascending=False)["Team"],
        y=filtered_teams.sort_values("Point Diff", ascending=False)["Point Diff"],
        marker_color=[
            "#2ecc71" if v > 0 else "#e74c3c"
            for v in filtered_teams.sort_values("Point Diff", ascending=False)["Point Diff"]
        ],
    )
)
fig_diff.update_layout(yaxis_title="Point Differential", xaxis_title="")
st.plotly_chart(fig_diff, use_container_width=True)

st.caption("Win Now Roll Out Dashboard — built with Streamlit")
