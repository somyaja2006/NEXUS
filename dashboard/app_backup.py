
import json
import streamlit as st
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent

st.set_page_config(
    page_title="NEXUS | Mission Dashboard",
    page_icon="⚡",
    layout="wide"
)

def load_json(path):
    try:
        with open(BASE / path, "r") as file:
            return json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        return None


activity = load_json("activity.json") or []
decisions = load_json("decisions.json") or []
performance = load_json("performance_testing/test_report.json") or {}
final_report = load_json("final_validation/final_report.json") or {}

# Styling
st.markdown("""
<style>
.stApp {
    background-color: #0b1020;
    color: #e5e7eb;
}
h1, h2, h3 {
    color: #f8fafc;
}
[data-testid="stMetric"] {
    background: #151d31;
    border: 1px solid #26334d;
    padding: 18px;
    border-radius: 12px;
}
[data-testid="stMetricValue"] {
    color: #38bdf8;
}
section[data-testid="stSidebar"] {
    background-color: #111827;
}
</style>
""", unsafe_allow_html=True)

# Sidebar
st.sidebar.title("⚡ NEXUS")
st.sidebar.caption("MISSION INTELLIGENCE SYSTEM")
st.sidebar.divider()

page = st.sidebar.radio(
    "NAVIGATION",
    ["Overview", "Agent Activity", "Performance", "Final Report"]
)

if st.sidebar.button("↻ Refresh Dashboard"):
    st.rerun()

st.sidebar.divider()
st.sidebar.caption("NEXUS | Team Project")

# Header
st.title("⚡ NEXUS Dashboard")
st.caption("Multi-Agent Mission Monitoring & Reporting")

scenario = activity[0].get("scenario", "Unknown") if activity else "Unknown"
mission_id = activity[0].get("mission_id", "N/A") if activity else "N/A"

st.markdown("---")

if page == "Overview":

    st.subheader("Mission Overview")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Agents", len(activity))
    col2.metric("Tasks Evaluated", len(decisions))
    col3.metric(
        "Tests Passed",
        performance.get("passed", 0)
    )
    col4.metric(
        "Tests Failed",
        performance.get("failed", 0)
    )

    st.markdown("### Mission Information")

    info1, info2 = st.columns(2)

    with info1:
        st.write("**Mission ID**")
        st.info(mission_id)

        st.write("**Scenario**")
        st.info(scenario.upper())

    with info2:
        st.write("**Performance Status**")
        st.success(performance.get("overall_result", "Unavailable"))

        st.write("**Final Validation**")
        status = final_report.get("validation_status", "Unavailable")

        if status == "PASSED":
            st.success(status)
        elif status == "FAILED":
            st.error(status)
        else:
            st.warning(status)

    st.markdown("### Agent Summary")

    if decisions:
        st.dataframe(
            decisions,
            use_container_width=True,
            hide_index=True
        )
    else:
        st.warning("No decision report found.")

elif page == "Agent Activity":

    st.subheader("Agent Activity Monitor")
    st.caption("Latest recorded agent activities")

    if activity:
        for agent in activity:
            with st.container(border=True):
                st.markdown(f"### {agent.get('agent', 'Unknown Agent')}")
                st.write("**Role:**", agent.get("role", "N/A"))
                st.write("**Task:**", agent.get("task", "N/A"))
                st.write("**Status:**", agent.get("status", "N/A"))
                st.caption("Timestamp: " + agent.get("timestamp", "N/A"))
    else:
        st.warning("No activity data available.")

elif page == "Performance":

    st.subheader("Performance Testing")
    st.caption("Chip Design Performance Results")

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Tests", performance.get("total_tests", 0))
    col2.metric("Passed", performance.get("passed", 0))
    col3.metric("Failed", performance.get("failed", 0))

    st.markdown("### Individual Test Results")

    test_results = performance.get("test_results", [])

    if test_results:
        st.dataframe(
            test_results,
            use_container_width=True,
            hide_index=True
        )

        chart_data = {
            "Test": [item["test"] for item in test_results],
            "Value": [item["value"] for item in test_results],
            "Limit": [item["limit"] for item in test_results]
        }

        st.markdown("### Actual Values vs Limits")
        st.bar_chart(
            chart_data,
            x="Test",
            y=["Value", "Limit"]
        )
    else:
        st.warning("No performance report available.")

elif page == "Final Report":

    st.subheader("Final Validation Report")

    status = final_report.get("validation_status", "Unavailable")

    if status == "PASSED":
        st.success("MISSION VALIDATION PASSED")
    elif status == "FAILED":
        st.error("MISSION VALIDATION FAILED")
    else:
        st.warning("Final report unavailable.")

    st.markdown("### Validation Reason")
    st.write(final_report.get("reason", "No reason available."))

    st.markdown("### Decision Summary")

    summary = final_report.get("decision_summary", [])

    if summary:
        st.dataframe(
            summary,
            use_container_width=True,
            hide_index=True
        )

  
st.markdown("---")
st.caption("NEXUS | Mission Monitoring & Reporting System")
