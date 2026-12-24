
import json
from pathlib import Path

import streamlit as st
import pandas as pd
import altair as alt

BASE = Path(__file__).resolve().parent.parent

# ================= PAGE CONFIG =================

st.set_page_config(
    page_title="NEXUS | Mission Intelligence",
    page_icon="⚡",
    layout="wide"
)

# ================= LOAD DATA =================

def load_json(path):
    try:
        with open(BASE / path, "r") as file:
            return json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        return None


activity = load_json("activity.json") or []
decisions = load_json("decisions.json") or []
final_report = load_json("final_validation/final_report.json") or {}

performance = (
    final_report.get("performance")
    or load_json("performance_testing/test_report.json")
    or {}
)

tests = performance.get("test_results", [])

mission_id = (
    activity[0].get("mission_id", "NEXUS_001")
    if activity else "NEXUS_001"
)

scenario = (
    activity[0].get("scenario", "Unknown")
    if activity else "Unknown"
)

validation = final_report.get("validation_status", "NO REPORT")
performance_status = performance.get("overall_result", "NO DATA")

decision_map = {
    d.get("agent"): d for d in decisions
}


# ================= CUSTOM DESIGN =================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background:
        radial-gradient(ellipse at 75% 0%, #102c4c 0%, transparent 38%),
        linear-gradient(135deg, #07111f, #0a1424 55%, #0b1729);
    color: #edf5ff;
}

header[data-testid="stHeader"] {
    background: transparent;
}

.block-container {
    padding-top: 2.2rem;
    padding-bottom: 3rem;
    max-width: 1500px;
}

[data-testid="stSidebar"] {
    background: #091323;
    border-right: 1px solid #20344e;
}

h1, h2, h3 {
    color: #f1f6ff !important;
}

p, label {
    color: #a8b9ce;
}

.hero {
    padding: 32px 36px;
    border: 1px solid #244b70;
    border-radius: 22px;
    background: linear-gradient(115deg, #102944, #102039 65%, #102d40);
    box-shadow: 0 15px 45px rgba(0,0,0,0.22);
    margin-bottom: 25px;
}

.eyebrow {
    color: #52d5ff;
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 3px;
}

.hero-title {
    color: #f3f8ff;
    font-size: 37px;
    font-weight: 800;
    margin-top: 12px;
}

.hero-subtitle {
    color: #a9bed5;
    font-size: 14px;
    margin-top: 8px;
}

.metric-card {
    background: linear-gradient(145deg, #142942, #101e31);
    border: 1px solid #29435f;
    border-radius: 17px;
    padding: 21px 22px;
    min-height: 125px;
}

.metric-label {
    color: #9db2c9;
    font-size: 12px;
    font-weight: 600;
}

.metric-value {
    color: #55d5ff;
    font-size: 34px;
    font-weight: 800;
    margin-top: 10px;
}

.metric-note {
    color: #8ca3bd;
    font-size: 11px;
    margin-top: 4px;
}

.panel {
    background: #101e30;
    border: 1px solid #263e59;
    border-radius: 18px;
    padding: 23px;
    margin-bottom: 18px;
}

.section-heading {
    font-size: 21px;
    font-weight: 800;
    color: #eff6ff;
    margin-top: 30px;
    margin-bottom: 5px;
}

.muted {
    color: #8fa5be;
    font-size: 12px;
}

.status-pass {
    color: #39e69a;
    background: rgba(28,190,125,0.12);
    border: 1px solid rgba(57,230,154,0.35);
    border-radius: 14px;
    padding: 17px 20px;
}

.status-fail {
    color: #ff777f;
    background: rgba(255,75,90,0.12);
    border: 1px solid rgba(255,100,110,0.35);
    border-radius: 14px;
    padding: 17px 20px;
}

.status-title {
    font-size: 11px;
    letter-spacing: 2px;
    font-weight: 800;
}

.status-value {
    font-size: 25px;
    font-weight: 800;
    margin-top: 7px;
}

.agent-card {
    background: linear-gradient(145deg, #152941, #101e30);
    border: 1px solid #29435f;
    border-radius: 15px;
    padding: 19px;
    min-height: 160px;
    margin-bottom: 12px;
}

.agent-name {
    color: #54d3ff;
    font-size: 12px;
    font-weight: 800;
    letter-spacing: 1px;
}

.agent-task {
    color: #f0f5fc;
    font-size: 15px;
    font-weight: 700;
    margin-top: 14px;
    min-height: 42px;
}

.agent-role {
    color: #8ea5be;
    font-size: 11px;
    margin-top: 8px;
}

.tag {
    display: inline-block;
    padding: 5px 10px;
    border-radius: 20px;
    font-size: 10px;
    font-weight: 800;
    margin-top: 12px;
}

.tag-pass {
    background: #123c35;
    color: #49e5a3;
}

.tag-fail {
    background: #45252f;
    color: #ff8991;
}

.tag-review {
    background: #46391e;
    color: #ffd27b;
}

/* MISSION TIMELINE */

.timeline-card {
    position: relative;
    background: linear-gradient(110deg, #142942, #101e30);
    border: 1px solid #29435f;
    border-radius: 16px;
    padding: 20px 23px;
    margin: 0 0 0 22px;
    min-height: 125px;
}

.timeline-dot {
    position: absolute;
    left: -34px;
    top: 28px;
    height: 19px;
    width: 19px;
    border-radius: 50%;
    border: 4px solid #0b1729;
}

.timeline-line {
    position: absolute;
    left: -26px;
    top: 48px;
    width: 3px;
    height: calc(100% + 14px);
    background: linear-gradient(#36c9f4, #245078);
}

.timeline-number {
    color: #52d5ff;
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 2px;
}

.timeline-agent {
    color: #f0f6ff;
    font-size: 18px;
    font-weight: 800;
    margin-top: 7px;
}

.timeline-task {
    color: #a9bed5;
    font-size: 13px;
    margin-top: 6px;
}

.timeline-result {
    font-size: 11px;
    font-weight: 800;
    margin-top: 12px;
}

.stButton > button {
    background: linear-gradient(100deg, #087fae, #2563eb);
    color: white;
    border: none;
    border-radius: 10px;
    font-weight: 700;
    padding: 9px 18px;
}

hr {
    border-color: #243950;
}

footer {
    visibility: hidden;
}
</style>
""", unsafe_allow_html=True)


# ================= REUSABLE FUNCTIONS =================

def metric(label, value, note):
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-label">{label}</div>
        <div class="metric-value">{value}</div>
        <div class="metric-note">{note}</div>
    </div>
    """, unsafe_allow_html=True)


def section(title, subtitle=""):
    st.markdown(f"""
    <div class="section-heading">{title}</div>
    <div class="muted">{subtitle}</div>
    """, unsafe_allow_html=True)


def status_tag(result):
    if result in ["In scope", "PASS", "PASSED", "completed"]:
        return '<span class="tag tag-pass">● IN SCOPE / PASS</span>'
    if result in ["Out of scope", "FAIL", "FAILED"]:
        return '<span class="tag tag-fail">● OUT OF SCOPE / FAIL</span>'
    return '<span class="tag tag-review">● NEEDS REVIEW</span>'



def show_timeline():
    if not activity:
        st.info("No mission activity available. Run the NEXUS demo first.")
        return

    for i, agent in enumerate(activity):
        name = agent.get("agent", f"Agent {i+1}")
        decision = decision_map.get(name, {})
        result = decision.get("result", "Not evaluated")

        if result == "In scope":
            color = "#39e69a"
            status_text = "IN SCOPE"
        elif result == "Out of scope":
            color = "#ff777f"
            status_text = "OUT OF SCOPE"
        else:
            color = "#ffd27b"
            status_text = "NEEDS REVIEW"

        timestamp = agent.get("timestamp", "Not available")
        timestamp = timestamp.replace("T", " ") if timestamp != "Not available" else timestamp

        role = agent.get("role", "MISSION AGENT").upper()
        task = agent.get("task", "No task assigned")
        execution = agent.get("status", "-").upper()

        html = f"""
        <div style="
            position:relative;
            margin:0 0 20px 12px;
            padding:24px 26px;
            background:linear-gradient(120deg,#142b45,#101c30);
            border:1px solid #294766;
            border-left:4px solid {color};
            border-radius:16px;
            box-shadow:0 8px 24px rgba(0,0,0,0.18);
        ">
            <div style="
                font-size:10px;
                font-weight:800;
                letter-spacing:2px;
                color:#52d5ff;
                margin-bottom:12px;
            ">
                EVENT 0{i+1} &nbsp; / &nbsp; {role}
            </div>

            <div style="
                font-size:21px;
                font-weight:800;
                color:#f1f6ff;
                margin-bottom:7px;
            ">
                {name}
            </div>

            <div style="
                font-size:14px;
                color:#a9bed5;
                margin-bottom:17px;
            ">
                {task}
            </div>

            <div style="
                display:inline-block;
                padding:7px 13px;
                border-radius:20px;
                background:{color}18;
                border:1px solid {color}66;
                color:{color};
                font-size:11px;
                font-weight:800;
                letter-spacing:1px;
            ">
                ● {status_text}
            </div>

            <div style="
                margin-top:17px;
                padding-top:13px;
                border-top:1px solid #29405a;
                color:#8fa5be;
                font-size:11px;
            ">
                EXECUTION: {execution}
                &nbsp;&nbsp; | &nbsp;&nbsp;
                {timestamp}
            </div>
        </div>
        """

        st.html(html)



# ================= SIDEBAR =================

with st.sidebar:

    st.markdown("""
    <div style="padding:8px 5px 24px 5px;">
        <div style="font-size:29px;font-weight:800;color:#f3f8ff;">
            ⚡ NEXUS
        </div>
        <div style="font-size:10px;letter-spacing:3px;color:#8fa6c0;margin-top:7px;">
            MISSION INTELLIGENCE
        </div>
    </div>
    <hr>
    """, unsafe_allow_html=True)

    st.markdown("##### NAVIGATION")

    page = st.radio(
        "Navigate",
        ["Overview", "Agent Activity", "Performance", "Final Report"],
        label_visibility="collapsed"
    )

    st.markdown("---")

    if st.button("↻ Refresh Dashboard", use_container_width=True):
        st.rerun()

    st.markdown("""
    <div style="margin-top:35px;color:#849bb5;font-size:11px;line-height:2;">
        NEXUS | TEAM PROJECT<br>
        MULTI-AGENT MONITORING<br>
        <span style="color:#52d5ff;">SYSTEM STATUS: ONLINE</span>
    </div>
    """, unsafe_allow_html=True)


# ================= HEADER =================

st.markdown("""
<div class="hero">
    <div class="eyebrow">NEXUS / MISSION CONTROL</div>
    <div class="hero-title">⚡ Mission Intelligence Center</div>
    <div class="hero-subtitle">
        Centralized visibility into agent activity, mission performance and validation results.
    </div>
</div>
""", unsafe_allow_html=True)


# ==================================================
# OVERVIEW
# ==================================================

if page == "Overview":

    section("Mission Overview", "Live summary of the latest generated mission report.")
    st.write("")

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        metric("TOTAL AGENTS", len(activity), "Agents in latest simulation")

    with c2:
        metric("TASKS EVALUATED", len(decisions), "Tasks reviewed")

    with c3:
        metric("TESTS PASSED", performance.get("passed", 0), "Performance checks passed")

    with c4:
        metric("TESTS FAILED", performance.get("failed", 0), "Performance checks failed")

    st.write("")

    left, right = st.columns([1.25, 1])

    with left:
        section("Mission Information", "Current simulation details")

        st.markdown(f"""
        <div class="panel">
            <div class="muted">MISSION IDENTIFIER</div>
            <div style="font-size:23px;font-weight:800;color:#53d4ff;margin-top:5px;">
                {mission_id}
            </div>
            <br>
            <div class="muted">EXECUTION SCENARIO</div>
            <div style="font-size:17px;font-weight:700;color:#eef5ff;margin-top:5px;">
                {str(scenario).upper()}
            </div>
        </div>
        """, unsafe_allow_html=True)

    with right:
        section("Overall Validation", "Combined mission result")

        is_passed = validation == "PASSED"
        box_class = "status-pass" if is_passed else "status-fail"
        symbol = "✓" if is_passed else "✕"

        st.markdown(f"""
        <div class="{box_class}">
            <div class="status-title">FINAL MISSION STATUS</div>
            <div class="status-value">{symbol} {validation}</div>
            <div style="font-size:12px;margin-top:8px;">
                {final_report.get("reason", "No validation report available")}
            </div>
        </div>
        """, unsafe_allow_html=True)

        st.write("")

        st.markdown(f"""
        <div class="panel">
            <div class="muted">PERFORMANCE STATUS</div>
            <div style="font-size:22px;font-weight:800;color:#53d4ff;margin-top:8px;">
                {performance_status}
            </div>
        </div>
        """, unsafe_allow_html=True)

    # NEW TIMELINE SECTION

    section(
        "Mission Execution Timeline",
        "Visual sequence of agent execution and task evaluation."
    )

    st.write("")
    show_timeline()

    # AGENT DEPLOYMENT

    section("Agent Deployment", "Quick overview of the four mission agents.")
    st.write("")

    agent_columns = st.columns(2)

    for i, agent in enumerate(activity):
        agent_name = agent.get("agent", f"Agent {i+1}")
        decision = decision_map.get(agent_name, {})
        result = decision.get("result", "Not evaluated")

        with agent_columns[i % 2]:
            st.markdown(f"""
            <div class="agent-card">
                <div class="agent-name">◈ {agent_name.upper()}</div>
                <div class="agent-task">{agent.get("task", "No task")}</div>
                <div class="agent-role">{agent.get("role", "Agent")}</div>
                {status_tag(result)}
            </div>
            """, unsafe_allow_html=True)


# ==================================================
# AGENT ACTIVITY
# ==================================================

elif page == "Agent Activity":

    section(
        "Agent Activity Monitor",
        "Detailed breakdown of the latest agent execution."
    )
    st.write("")

    show_timeline()

    if decisions:
        st.write("")
        section("Decision Summary", "Task evaluation records")
        st.dataframe(
            pd.DataFrame(decisions),
            use_container_width=True,
            hide_index=True
        )


# ==================================================
# PERFORMANCE
# ==================================================

elif page == "Performance":

    section(
        "Performance Analytics",
        "Measured values compared with their configured limits."
    )
    st.write("")

    if not tests:
        st.warning("No performance report found. Run the NEXUS demo first.")

    else:
        cols = st.columns(len(tests))

        for i, test in enumerate(tests):
            with cols[i]:
                passed = test.get("status") == "PASS"
                color = "#39e69a" if passed else "#ff777f"
                label = "WITHIN LIMIT" if passed else "LIMIT EXCEEDED"

                st.markdown(f"""
                <div class="metric-card">
                    <div class="metric-label">{test.get("test", "Test")}</div>
                    <div class="metric-value">{test.get("value", 0)}</div>
                    <div class="metric-note">
                        Allowed limit: {test.get("limit", 0)}
                    </div>
                    <div style="font-size:11px;font-weight:800;color:{color};margin-top:12px;">
                        ● {label}
                    </div>
                </div>
                """, unsafe_allow_html=True)

        st.write("")

        section(
            "Performance Comparison",
            "Actual measurements versus allowed thresholds."
        )

        df = pd.DataFrame(tests)

        chart_data = df.melt(
            id_vars=["test"],
            value_vars=["value", "limit"],
            var_name="measurement",
            value_name="amount"
        )

        chart = alt.Chart(chart_data).mark_bar(
            cornerRadiusEnd=5,
            height=28
        ).encode(
            x=alt.X("amount:Q", title="Measured value"),
            y=alt.Y("test:N", title=None, sort=None),
            color=alt.Color(
                "measurement:N",
                scale=alt.Scale(
                    domain=["value", "limit"],
                    range=["#36c9f4", "#647995"]
                ),
                legend=alt.Legend(title="Measurement")
            ),
            tooltip=["test", "measurement", "amount"]
        ).properties(
            height=250,
            background="#101e30"
        )

        st.altair_chart(chart, use_container_width=True)

        st.write("")

        section("Detailed Performance Report")

        st.dataframe(
            df.rename(columns={
                "test": "Test",
                "value": "Actual Value",
                "limit": "Allowed Limit",
                "status": "Result"
            }),
            use_container_width=True,
            hide_index=True
        )


# ==================================================
# FINAL REPORT
# ==================================================

elif page == "Final Report":

    section(
        "Final Mission Report",
        "Consolidated outcome of mission evaluation and performance testing."
    )
    st.write("")

    passed = validation == "PASSED"
    report_color = "#39e69a" if passed else "#ff777f"
    report_symbol = "✓" if passed else "✕"

    st.markdown(f"""
    <div class="hero" style="border-color:{report_color};">
        <div class="eyebrow">FINAL VALIDATION RESULT</div>
        <div style="font-size:38px;font-weight:800;color:{report_color};margin-top:15px;">
            {report_symbol} {validation}
        </div>
        <div class="hero-subtitle">
            {final_report.get("reason", "No validation details available")}
        </div>
    </div>
    """, unsafe_allow_html=True)

    a, b, c = st.columns(3)

    with a:
        metric("MISSION ID", mission_id, "Latest mission")

    with b:
        metric("PERFORMANCE", performance_status, "Performance result")

    with c:
        metric("AGENTS REVIEWED", len(decisions), "Decision records")

    st.write("")

    section("Agent Decision Records")

    if decisions:
        st.dataframe(
            pd.DataFrame(decisions),
            use_container_width=True,
            hide_index=True
        )

    st.write("")

    section(
        "Complete JSON Report",
        "Raw consolidated report generated by the validation module."
    )

    if final_report:
        st.json(final_report, expanded=False)
    else:
        st.warning("Final report not found. Run the NEXUS demo first.")


# ================= FOOTER =================

st.markdown("""
<hr>
<div style="text-align:center;padding:20px;color:#849bb5;font-size:11px;">
    ⚡ NEXUS | MISSION INTELLIGENCE SYSTEM
    <br><br>
    MULTI-AGENT SIMULATION • PERFORMANCE ANALYTICS • VALIDATION REPORTING
</div>
""", unsafe_allow_html=True)
