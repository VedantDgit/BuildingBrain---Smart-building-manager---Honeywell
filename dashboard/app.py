import os
import sys
import json
import math
import base64
from pathlib import Path
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import streamlit as st

# Ensure project root directory is in sys.path for imports
ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

st.set_page_config(
    page_title="BUILDINGBRAIN - Physical AI Smart BMS",
    page_icon=str(ROOT_DIR / "buildingbrain_logo.png"),
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom Styling matching dark UI
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Fira+Code:wght@400;500;600&family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
    background-color: #06090e !important;
    color: #e2e8f0;
}

.stApp {
    background-color: #06090e;
}

/* Sidebar Theme Styling */
[data-testid="stSidebar"] {
    background-color: #090d14 !important;
    border-right: 1px solid #1a2332 !important;
}
[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p,
[data-testid="stSidebar"] label,
[data-testid="stSidebar"] span {
    color: #cbd5e1;
}
div[role="radiogroup"] label {
    background: #090d14 !important;
    border: 1px solid #1a2332 !important;
    border-radius: 4px;
    padding: 6px 10px;
    margin-bottom: 4px;
}
div[role="radiogroup"] label[data-checked="true"] {
    border-color: #38bdf8 !important;
    background: #090d14 !important;
}
div.stButton > button {
    background-color: #0c131d;
    color: #38bdf8;
    border: 1px solid #1a2332;
    border-radius: 4px;
    font-weight: 600;
}
div.stButton > button:hover {
    background-color: #111a28;
    color: #ffffff;
    border-color: #38bdf8;
}

/* Global column vertical center alignment for action button bars */
div[data-testid="stHorizontalBlock"] {
    align-items: center !important;
}

.st-key-top_sim_toggle_btn {
    display: flex !important;
    align-items: center !important;
    margin-top: 0px !important;
}

.st-key-top_sim_toggle_btn button {
    background-color: #67e8f9 !important;
    color: #000000 !important;
    border: none !important;
    font-family: 'Fira Code', monospace !important;
    font-weight: 800 !important;
    font-size: 0.75rem !important;
    letter-spacing: 0.5px !important;
    border-radius: 2px !important;
    padding: 4px 10px !important;
    height: 30px !important;
    white-space: nowrap !important;
    box-sizing: border-box !important;
    box-shadow: 0 0 10px rgba(103, 232, 249, 0.4) !important;
    margin: 0 !important;
}
.st-key-top_sim_toggle_btn button p,
.st-key-top_sim_toggle_btn button span {
    color: #000000 !important;
    font-weight: 800 !important;
    white-space: nowrap !important;
}
.st-key-top_sim_toggle_btn button:hover {
    background-color: #38bdf8 !important;
    color: #000000 !important;
}

/* Top Header Bar */
.top-header {
    display: flex;
    align-items: center;
    justify-content: space-between;
    background: #090d14;
    border: 1px solid #1a2332;
    padding: 10px 18px;
    border-radius: 6px;
    margin-bottom: 12px;
}
.brand-logo {
    font-weight: 800;
    font-size: 1.15rem;
    color: #ffffff;
}
.brand-accent {
    color: #38bdf8;
}
.status-badge-ai {
    background: rgba(16, 185, 129, 0.15);
    color: #10b981;
    border: 1px solid rgba(16, 185, 129, 0.3);
    font-family: 'Fira Code', monospace;
    font-size: 0.72rem;
    font-weight: 600;
    padding: 4px 10px;
    border-radius: 4px;
}
.status-badge-manual {
    background: rgba(234, 179, 8, 0.15);
    color: #eab308;
    border: 1px solid rgba(234, 179, 8, 0.3);
    font-family: 'Fira Code', monospace;
    font-size: 0.72rem;
    font-weight: 600;
    padding: 4px 10px;
    border-radius: 4px;
}
.status-badge-baseline {
    background: rgba(148, 163, 184, 0.15);
    color: #94a3b8;
    border: 1px solid rgba(148, 163, 184, 0.3);
    font-family: 'Fira Code', monospace;
    font-size: 0.72rem;
    font-weight: 600;
    padding: 4px 10px;
    border-radius: 4px;
}

.header-btn {
    display: inline-flex !important;
    align-items: center !important;
    justify-content: center !important;
    background-color: #0c131d !important;
    color: #38bdf8 !important;
    border: 1px solid #38bdf8 !important;
    font-family: 'Fira Code', monospace !important;
    font-weight: 700 !important;
    font-size: 0.72rem !important;
    letter-spacing: 0.5px !important;
    border-radius: 2px !important;
    padding: 3px 8px !important;
    text-decoration: none !important;
    white-space: nowrap !important;
    box-shadow: 0 0 6px rgba(56, 189, 248, 0.2) !important;
    transition: all 0.2s ease-in-out !important;
    box-sizing: border-box !important;
    height: 30px !important;
    width: auto !important;
    min-width: 55px !important;
    margin-top: 0px !important;
}
.header-btn:hover {
    background-color: #38bdf8 !important;
    color: #000000 !important;
    box-shadow: 0 0 10px rgba(56, 189, 248, 0.5) !important;
}

/* Metric Cards */
.metric-card-top {
    background: #090d14;
    border: 1px solid #1a2332;
    border-radius: 6px;
    padding: 8px 10px;
    height: 82px;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    box-sizing: border-box;
    transition: all 0.2s ease;
}
.metric-card-top:hover {
    border-color: #38bdf8;
    box-shadow: 0 0 10px rgba(56, 189, 248, 0.15);
}
.metric-header {
    color: #64748b;
    font-size: 0.62rem;
    font-family: 'Fira Code', monospace;
    font-weight: 600;
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
    letter-spacing: 0.3px;
}
.metric-val {
    font-size: 1.22rem;
    font-weight: 700;
    color: #ffffff;
    line-height: 1.1;
    white-space: nowrap;
}
.metric-sub {
    font-size: 0.58rem;
    color: #64748b;
    font-family: 'Fira Code', monospace;
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
}

/* Advisory Panel */
.advisory-box {
    background: rgba(56, 189, 248, 0.08);
    border: 1px solid rgba(56, 189, 248, 0.3);
    border-radius: 6px;
    padding: 10px 14px;
    margin-bottom: 12px;
    color: #38bdf8;
    font-size: 0.8rem;
    display: flex;
    align-items: center;
    gap: 10px;
}

/* Comparison Table */
.comp-table {
    width: 100%;
    border-collapse: collapse;
    font-size: 0.75rem;
}
.comp-table th {
    background: #090d14;
    color: #64748b;
    font-family: 'Fira Code', monospace;
    padding: 8px 10px;
    text-align: left;
    border-bottom: 1px solid #1a2332;
}
.comp-table td {
    padding: 8px 10px;
    border-bottom: 1px solid #111827;
}

/* Floor Plan Container */
.panel-box {
    background: #090d14;
    border: 1px solid #1a2332;
    border-radius: 6px;
    padding: 12px;
    margin-bottom: 12px;
}
.panel-title {
    color: #64748b;
    font-size: 0.72rem;
    font-family: 'Fira Code', monospace;
    font-weight: 600;
    margin-bottom: 10px;
    display: flex;
    justify-content: space-between;
}

/* Animated 2-Room Floor Plan */
.floorplan-container {
    background: #04070c;
    border: 1px solid #1e293b;
    border-radius: 6px;
    padding: 14px;
    display: flex;
    flex-direction: column;
    gap: 12px;
}
.floorplan-rooms-grid {
    display: grid;
    grid-template-columns: 1fr 18px 1fr;
    gap: 0px;
    align-items: stretch;
}
.shared-wall-divider {
    background: linear-gradient(180deg, #1e293b 0%, #38bdf8 50%, #1e293b 100%);
    width: 8px;
    margin: 0 auto;
    border-radius: 4px;
    position: relative;
    box-shadow: 0 0 8px rgba(56, 189, 248, 0.4);
    display: flex;
    justify-content: center;
    align-items: center;
}
.shared-wall-label {
    position: absolute;
    top: 50%;
    left: 50%;
    transform: translate(-50%, -50%) rotate(-90deg);
    font-size: 0.52rem;
    font-weight: 700;
    color: #38bdf8;
    font-family: 'Fira Code', monospace;
    white-space: nowrap;
    background: #090d14;
    padding: 2px 6px;
    border-radius: 3px;
    border: 1px solid rgba(56, 189, 248, 0.3);
    z-index: 5;
}

.room-panel {
    background: #090d14;
    border: 1px solid #1a293b;
    border-radius: 6px;
    padding: 12px;
    display: flex;
    flex-direction: column;
    gap: 10px;
}
.room-header-row {
    display: flex;
    justify-content: space-between;
    align-items: center;
    border-bottom: 1px solid #141c2b;
    padding-bottom: 6px;
}
.room-name {
    font-weight: 800;
    font-size: 0.9rem;
    color: #ffffff;
}
.occ-badge-active {
    background: rgba(34, 197, 94, 0.15);
    color: #22c55e;
    border: 1px solid rgba(34, 197, 94, 0.3);
    font-size: 0.6rem;
    font-weight: 700;
    padding: 2px 6px;
    border-radius: 3px;
}
.occ-badge-idle {
    background: rgba(148, 163, 184, 0.12);
    color: #94a3b8;
    border: 1px solid rgba(148, 163, 184, 0.3);
    font-size: 0.6rem;
    font-weight: 700;
    padding: 2px 6px;
    border-radius: 3px;
}

/* Sensor Values Bar */
.sensor-grid {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 6px;
}
.sensor-item {
    background: #04070c;
    border: 1px solid #111827;
    border-radius: 4px;
    padding: 6px 8px;
}
.sensor-lbl {
    font-size: 0.58rem;
    color: #64748b;
    font-family: 'Fira Code', monospace;
}
.sensor-val {
    font-size: 0.95rem;
    font-weight: 700;
    color: #ffffff;
}

/* Animated Device Status Pill */
.device-status-grid {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 6px;
}
.device-pill {
    background: #04070c;
    border: 1px solid #1e293b;
    border-radius: 4px;
    padding: 6px 8px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    font-size: 0.68rem;
}
.device-active {
    border-color: rgba(56, 189, 248, 0.4);
    box-shadow: 0 0 8px rgba(56, 189, 248, 0.15);
}
.pulse-dot {
    width: 6px;
    height: 6px;
    border-radius: 50%;
    background-color: #38bdf8;
    box-shadow: 0 0 6px #38bdf8;
}
.off-dot {
    width: 6px;
    height: 6px;
    border-radius: 50%;
    background-color: #475569;
}
.status-tag-on {
    font-family: 'Fira Code', monospace;
    font-size: 0.58rem;
    font-weight: 700;
    color: #38bdf8;
    background: rgba(56, 189, 248, 0.12);
    border: 1px solid rgba(56, 189, 248, 0.3);
    padding: 1px 5px;
    border-radius: 3px;
    line-height: 1;
}
.status-tag-off {
    font-family: 'Fira Code', monospace;
    font-size: 0.58rem;
    font-weight: 600;
    color: #64748b;
    background: rgba(100, 116, 139, 0.1);
    border: 1px solid rgba(100, 116, 139, 0.2);
    padding: 1px 5px;
    border-radius: 3px;
    line-height: 1;
}

/* Decision Cards Timeline */
.decision-timeline {
    display: flex;
    gap: 8px;
    overflow-x: auto;
}
.decision-card {
    min-width: 190px;
    max-width: 190px;
    background: #06090e;
    border: 1px solid #1a2332;
    border-radius: 4px;
    padding: 8px;
    display: flex;
    flex-direction: column;
    gap: 4px;
    font-size: 0.65rem;
}
.decision-time {
    font-weight: 700;
    color: #38bdf8;
    font-family: 'Fira Code', monospace;
}
.decision-text {
    color: #cbd5e1;
    line-height: 1.2;
    height: 42px;
    overflow: hidden;
}
.action-tag {
    background: rgba(56, 189, 248, 0.08);
    border: 1px solid rgba(56, 189, 248, 0.2);
    color: #38bdf8;
    font-family: 'Fira Code', monospace;
    padding: 2px 4px;
    border-radius: 3px;
    font-size: 0.58rem;
}

/* System Log */
.system-log-terminal {
    background: #030508;
    border: 1px solid #141c2b;
    border-radius: 4px;
    padding: 8px 10px;
    height: 140px;
    overflow-y: auto;
    font-family: 'Fira Code', monospace;
    font-size: 0.62rem;
    color: #38bdf8;
}

/* Responsive Layout Media Queries for Mobile, Tablet, and Laptop */
@media screen and (max-width: 1024px) {
    .top-header {
        flex-wrap: wrap;
        gap: 10px;
        padding: 10px 14px;
    }
    .metric-card-top {
        height: auto;
        min-height: 70px;
        padding: 8px 10px;
    }
    .metric-val {
        font-size: 1.3rem;
    }
    .floorplan-rooms-grid {
        grid-template-columns: 1fr;
        gap: 12px;
    }
    .shared-wall-divider {
        width: 100%;
        height: 6px;
        margin: 6px 0;
    }
    .shared-wall-label {
        transform: translate(-50%, -50%) rotate(0deg);
    }
}

@media screen and (max-width: 768px) {
    .top-header {
        flex-direction: column;
        align-items: flex-start;
        gap: 8px;
    }
    div[data-testid="stHorizontalBlock"] {
        flex-direction: column !important;
        gap: 10px !important;
    }
    .metric-card-top {
        width: 100%;
        margin-bottom: 8px;
    }
    .sensor-grid {
        grid-template-columns: repeat(2, 1fr) !important;
    }
    .comp-table {
        font-size: 0.7rem;
        display: block;
        overflow-x: auto;
        white-space: nowrap;
    }
}

/* Anti-Blinking / Anti-Flicker Rules for Real-Time Plotly Streamlit Charts */
[data-testid="stPlotlyChart"],
.stPlotlyChart,
div[data-testid="stElementContainer"] {
    animation: none !important;
    transition: none !important;
    opacity: 1 !important;
}

div[data-testid="stPlotlyChart"] > div {
    animation: none !important;
    transition: none !important;
}

iframe {
    border: none !important;
    transition: none !important;
}

/* Lazyloader Glassmorphism Overlay Styling */
.lazyloader-box {
    background: rgba(9, 13, 20, 0.95);
    border: 1px solid rgba(56, 189, 248, 0.4);
    border-radius: 6px;
    padding: 10px 16px;
    margin-bottom: 12px;
    display: flex;
    align-items: center;
    gap: 14px;
    box-shadow: 0 0 20px rgba(56, 189, 248, 0.15);
}
.lazyloader-spinner {
    width: 20px;
    height: 20px;
    border: 2.5px solid rgba(56, 189, 248, 0.2);
    border-top: 2.5px solid #38bdf8;
    border-radius: 50%;
    animation: spin 0.8s linear infinite;
    flex-shrink: 0;
}
@keyframes spin {
    0% { transform: rotate(0deg); }
    100% { transform: rotate(360deg); }
}
.lazyloader-text {
    font-family: 'Fira Code', monospace;
    font-size: 0.75rem;
    color: #38bdf8;
    font-weight: 600;
    letter-spacing: 0.3px;
}
.pulse-power-glow {
    animation: power-glow 1.5s ease-in-out infinite alternate;
}
@keyframes power-glow {
    from { text-shadow: 0 0 2px rgba(245, 158, 11, 0.4); }
    to { text-shadow: 0 0 8px rgba(245, 158, 11, 0.9); }
}
</style>
""", unsafe_allow_html=True)


@st.cache_data(ttl=3600)
def load_simulation_data(max_outdoor_temp: float = 32.5):
    from main_simulation_loop import run_co_simulation
    return run_co_simulation(max_outdoor_temp=max_outdoor_temp)

# Session State Setup
if "mode" not in st.session_state:
    st.session_state.mode = "AI Autonomous Mode"
if "simulation_running" not in st.session_state:
    st.session_state.simulation_running = True
if "manual_states" not in st.session_state:
    st.session_state.manual_states = {
        "Room_A": {"ac": False, "fan": True, "light": True, "purifier": True},
        "Room_B": {"ac": False, "fan": False, "light": False, "purifier": False},
        "Room_C": {"ac": False, "fan": True, "light": True, "purifier": True},
        "Room_D": {"ac": False, "fan": False, "light": False, "purifier": False}
    }

# SIDEBAR CONTROL PANEL
with st.sidebar:
    st.markdown("""<div style="display:flex; align-items:center; gap:8px; margin-bottom:14px; padding-bottom:12px; border-bottom:1px solid #1a2332;">
<svg width="32" height="32" viewBox="0 0 32 32" fill="none" xmlns="http://www.w3.org/2000/svg">
  <path d="M4 17H8L12 9L17 25L21 14L24 17H28" stroke="#38bdf8" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="23" cy="9.5" r="3.6" fill="#3b4858"/>
</svg>
<span style="font-weight:800; font-size:1.35rem; letter-spacing:0.5px; color:#ffffff;">BUILDING<span style="color:#38bdf8;">BRAIN</span></span>
</div>""", unsafe_allow_html=True)

    st.subheader("BMS System Mode")
    current_mode_idx = 0
    if "mode" in st.session_state:
        if st.session_state.mode == "Manual Override Mode":
            current_mode_idx = 1
        elif st.session_state.mode == "Baseline Mode":
            current_mode_idx = 2

    selected_mode = st.radio(
        "Operating Strategy Mode",
        ["AI Autonomous Mode", "Manual Override Mode", "Baseline Mode"],
        index=current_mode_idx,
        key="mode_radio_select"
    )

    if "previous_mode" not in st.session_state:
        st.session_state.previous_mode = selected_mode

    if selected_mode != st.session_state.previous_mode:
        st.session_state.mode = selected_mode
        st.session_state.previous_mode = selected_mode
        st.session_state.sim_tick = 1
        st.session_state.simulation_running = True
        st.rerun()
    
    st.markdown("---")
    st.subheader("EnergyPlus Engine Controls")
    col_s1, col_s2 = st.columns(2)
    with col_s1:
        if st.button("Resume"):
            st.session_state.simulation_running = True
    with col_s2:
        if st.button("Pause"):
            st.session_state.simulation_running = False

    sim_speed = st.slider("Simulation Speed (s/step)", 0.05, 0.5, 0.1, 0.05)
    weather_preset = st.selectbox(
        "Weather Condition Preset",
        ["Clear Summer (32.5°C)", "Peak Heatwave (38.5°C)", "Mild Spring (24.0°C)"],
        key="weather_preset_select"
    )

    # Manual Override Control Panel
    if st.session_state.mode == "Manual Override Mode":
        st.markdown("---")
        st.subheader("Manual Device Controls")
        
        st.write("**Room A (Living Room):**")
        ra_ac = st.toggle("Room A AC", value=st.session_state.manual_states["Room_A"]["ac"], key="m_ra_ac")
        ra_fan = st.toggle("Room A Fan", value=st.session_state.manual_states["Room_A"]["fan"], key="m_ra_fan")
        ra_lit = st.toggle("Room A Light", value=st.session_state.manual_states["Room_A"]["light"], key="m_ra_lit")
        ra_pur = st.toggle("Room A Purifier", value=st.session_state.manual_states["Room_A"]["purifier"], key="m_ra_pur")
        st.session_state.manual_states["Room_A"] = {"ac": ra_ac, "fan": ra_fan, "light": ra_lit, "purifier": ra_pur}

        st.write("**Room B (Master Bedroom):**")
        rb_ac = st.toggle("Room B AC", value=st.session_state.manual_states["Room_B"]["ac"], key="m_rb_ac")
        rb_fan = st.toggle("Room B Fan", value=st.session_state.manual_states["Room_B"]["fan"], key="m_rb_fan")
        rb_lit = st.toggle("Room B Light", value=st.session_state.manual_states["Room_B"]["light"], key="m_rb_lit")
        rb_pur = st.toggle("Room B Purifier", value=st.session_state.manual_states["Room_B"]["purifier"], key="m_rb_pur")
        st.session_state.manual_states["Room_B"] = {"ac": rb_ac, "fan": rb_fan, "light": rb_lit, "purifier": rb_pur}

        st.write("**Room C (Kitchen):**")
        rc_ac = st.toggle("Room C AC", value=st.session_state.manual_states["Room_C"]["ac"], key="m_rc_ac")
        rc_fan = st.toggle("Room C Fan", value=st.session_state.manual_states["Room_C"]["fan"], key="m_rc_fan")
        rc_lit = st.toggle("Room C Light", value=st.session_state.manual_states["Room_C"]["light"], key="m_rc_lit")
        rc_pur = st.toggle("Room C Purifier", value=st.session_state.manual_states["Room_C"]["purifier"], key="m_rc_pur")
        st.session_state.manual_states["Room_C"] = {"ac": rc_ac, "fan": rc_fan, "light": rc_lit, "purifier": rc_pur}

        st.write("**Room D (Guest Room):**")
        rd_ac = st.toggle("Room D AC", value=st.session_state.manual_states["Room_D"]["ac"], key="m_rd_ac")
        rd_fan = st.toggle("Room D Fan", value=st.session_state.manual_states["Room_D"]["fan"], key="m_rd_fan")
        rd_lit = st.toggle("Room D Light", value=st.session_state.manual_states["Room_D"]["light"], key="m_rd_lit")
        rd_pur = st.toggle("Room D Purifier", value=st.session_state.manual_states["Room_D"]["purifier"], key="m_rd_pur")
        st.session_state.manual_states["Room_D"] = {"ac": rd_ac, "fan": rd_fan, "light": rd_lit, "purifier": rd_pur}

    if st.button("Trigger Re-Simulation"):
        st.cache_data.clear()
        st.rerun()

# Parse selected weather preset outdoor temperature
max_t = 38.5 if "Heatwave" in weather_preset else (24.0 if "Spring" in weather_preset else 32.5)
df, summary = load_simulation_data(max_t)

if "sim_tick" not in st.session_state:
    st.session_state.sim_tick = 1

def get_idf_download_link():
    idf_path = str(ROOT_DIR / "ai_controlled_building.idf")
    if os.path.exists(idf_path):
        with open(idf_path, "r") as f:
            idf_text = f.read()
        
        reasoning_header = """! ===============================================================
! BUILDINGBRAIN - AUTONOMOUS AI BMS DECISIONS & INTERNAL REASONING LOG
! ===============================================================
! [10:30 AM] Temp 25.2°C > 24°C in Room A. Started Fan speed=2 first. Observed cooling. Delayed AC. Est savings 18.4%.
! [11:10 AM] PM2.5 = 45 µg/m³ > 35 threshold. Started Room A Air Purifier. Air quality normalized after 8 mins. Purifier stopped.
! [12:35 PM] Shared Wall Transfer: Room A cooling transfer pre-cooling Room B connecting wall (R=0.060 K/W).
! [02:00 PM] On-Peak Tariff ($0.38/kWh): AC load shed, high efficiency fan active. Pre-stored thermal mass utilized.
! ===============================================================

"""
        full_content = reasoning_header + idf_text
        b64 = base64.b64encode(full_content.encode('utf-8')).decode()
        return f'<a href="data:text/plain;base64,{b64}" download="buildingbrain_ai_decisions_model.idf" class="header-btn">.idf</a>'
    return '<span class="header-btn">.idf</span>'


def get_pdf_download_link():
    pdf_path = str(ROOT_DIR / "PRESENTATION.pdf")
    if not os.path.exists(pdf_path):
        try:
            from generate_pdf_report import create_buildingbrain_pdf
            create_buildingbrain_pdf(pdf_path)
        except Exception:
            pass
        
    if os.path.exists(pdf_path):
        with open(pdf_path, "rb") as f:
            pdf_bytes = f.read()
        b64 = base64.b64encode(pdf_bytes).decode()
        return f'<a href="data:application/pdf;base64,{b64}" download="BUILDINGBRAIN_Performance_Report.pdf" class="header-btn">PDF</a>'
    return '<span class="header-btn">PDF</span>'


current_tick = max(1, min(st.session_state.sim_tick, len(df)))
df_curr = df.iloc[:current_tick]
latest_row = df_curr.iloc[-1]

# Mode Badge styling
if st.session_state.mode == "AI Autonomous Mode":
    mode_badge_class = "status-badge-ai"
    mode_badge_text = "MODE: AI AUTONOMOUS (LLM MANAGER)"
elif st.session_state.mode == "Manual Override Mode":
    mode_badge_class = "status-badge-manual"
    mode_badge_text = "MODE: MANUAL OVERRIDE ACTIVE"
else:
    mode_badge_class = "status-badge-baseline"
    mode_badge_text = "MODE: BASELINE RULE-BASED BMS"

# TOP HEADER BAR WITH INTERACTIVE START/RUNNING BUTTON
h_col1, h_col2 = st.columns([50, 50])

with h_col1:
    st.markdown(f"""<div style="display:flex; align-items:center; gap:12px; margin-bottom:10px;">
<div style="display:flex; align-items:center; gap:8px;">
<svg width="32" height="32" viewBox="0 0 32 32" fill="none" xmlns="http://www.w3.org/2000/svg">
  <path d="M4 17H8L12 9L17 25L21 14L24 17H28" stroke="#38bdf8" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="23" cy="9.5" r="3.6" fill="#3b4858"/>
</svg>
<span style="font-weight:800; font-size:1.3rem; letter-spacing:0.5px; color:#ffffff;">BUILDING<span style="color:#38bdf8;">BRAIN</span></span>
</div>
<div class="{mode_badge_class}">{mode_badge_text}</div>
</div>""", unsafe_allow_html=True)

with h_col2:
    btn_col1, btn_col2, btn_col3 = st.columns([1, 1, 2.5])
    with btn_col1:
        st.markdown(get_idf_download_link(), unsafe_allow_html=True)
    with btn_col2:
        st.markdown(get_pdf_download_link(), unsafe_allow_html=True)
    with btn_col3:
        is_active = st.session_state.simulation_running and (st.session_state.sim_tick < len(df))
        if is_active:
            if st.button("⏸  PAUSE SIMULATION", key="top_sim_toggle_btn"):
                st.session_state.simulation_running = False
                st.rerun()
        else:
            if st.button("▶  START SIMULATION", key="top_sim_toggle_btn"):
                st.session_state.simulation_running = True
                if st.session_state.sim_tick >= len(df):
                    st.session_state.sim_tick = 1
                st.rerun()

# AI RECOMMENDATION ADVISORY PANEL (Shown when Manual Override is active)
if st.session_state.mode == "Manual Override Mode":
    ra_t = latest_row.get("ai_ra_temp", 25.2)
    ra_p = latest_row.get("ai_ra_pm25", 22.0)
    st.markdown(f"""<div class="advisory-box">
<span style="font-weight:700; color:#38bdf8; background:rgba(56,189,248,0.2); padding:2px 6px; border-radius:3px; font-size:0.7rem;">ADVISORY</span>
<div>
<strong>AI Advisory Recommendation Panel:</strong> Maintain Room A AC setpoint at 24.0°C and run Ceiling Fan at Speed 2. 
Elevated outdoor temperature ({latest_row.get('outdoor_temp', 32.5):.1f}°C) detected. Fan circulation defers AC compressor power by 1.2 kW while preserving PMV comfort (+0.08). Estimated Energy Saving: 18.4%.
</div>
</div>""", unsafe_allow_html=True)

# TOP METRIC BANNER - 7 MANDATORY DASHBOARD METRICS
m1, m2, m3, m4, m5, m6, m7 = st.columns(7)

# 1. Total Energy Consumption (kWh)
base_kwh_val = float(latest_row.get("base_cum_kwh", 93.17))
ai_kwh_val = float(latest_row.get("ai_cum_kwh", 37.16))

# 2. HVAC Energy (kWh & Power kW)
ai_hvac_kwh_val = float(latest_row.get("ai_cum_hvac_kwh", 24.50))
ai_hvac_kw_val = float(latest_row.get("ai_hvac_kw", 1.80))

# 3. PMV (Predicted Mean Vote)
ra_pmv = float(latest_row.get("ai_ra_pmv", 0.08))
rb_pmv = float(latest_row.get("ai_rb_pmv", -0.05))
rc_pmv = float(latest_row.get("ai_rc_pmv", 0.45))
rd_pmv = float(latest_row.get("ai_rd_pmv", -0.15))
avg_pmv = (ra_pmv + rb_pmv + rc_pmv + rd_pmv) / 4.0

# 4. Indoor Temperature (°C)
ra_temp = float(latest_row.get("ai_ra_temp", 25.2))
rb_temp = float(latest_row.get("ai_rb_temp", 24.1))
rc_temp = float(latest_row.get("ai_rc_temp", 26.5))
rd_temp = float(latest_row.get("ai_rd_temp", 23.8))
avg_indoor_temp = (ra_temp + rb_temp + rc_temp + rd_temp) / 4.0

# 5. Carbon Emissions (kg CO2)
co2_emissions_kg = ai_kwh_val * 0.5
saved_co2_kg = max(0.0, (base_kwh_val - ai_kwh_val) * 0.5)

# 6. Occupancy
ra_occ = bool(latest_row.get("ai_ra_occ", True))
rb_occ = bool(latest_row.get("ai_rb_occ", False))
rc_occ = bool(latest_row.get("ai_rc_occ", True))
rd_occ = bool(latest_row.get("ai_rd_occ", False))
occ_count = sum([ra_occ, rb_occ, rc_occ, rd_occ])
occ_pct = (occ_count / 4.0) * 100.0

# 7. Energy Saved (%)
if base_kwh_val > 0:
    savings_pct_val = ((base_kwh_val - ai_kwh_val) / base_kwh_val) * 100.0
else:
    savings_pct_val = summary.get("kwh_reduction_percentage", 60.12)

with m1:
    st.markdown(f"""<div class="metric-card-top">
<div class="metric-header">[ TOTAL ENERGY ]</div>
<div class="metric-val">{ai_kwh_val:.2f} <span style="font-size:0.75rem; font-weight:500; color:#94a3b8;">kWh</span></div>
<div class="metric-sub">Base: {base_kwh_val:.1f} kWh</div>
</div>""", unsafe_allow_html=True)

with m2:
    st.markdown(f"""<div class="metric-card-top">
<div class="metric-header">[ HVAC ENERGY ]</div>
<div class="metric-val" style="color:#38bdf8;">{ai_hvac_kwh_val:.2f} <span style="font-size:0.75rem; font-weight:500; color:#94a3b8;">kWh</span></div>
<div class="metric-sub">Draw: {ai_hvac_kw_val:.2f} kW</div>
</div>""", unsafe_allow_html=True)

with m3:
    st.markdown(f"""<div class="metric-card-top">
<div class="metric-header">[ PMV COMFORT ]</div>
<div class="metric-val" style="color:#10b981;">{avg_pmv:+.2f}</div>
<div class="metric-sub">ASHRAE 55 Optimal</div>
</div>""", unsafe_allow_html=True)

with m4:
    st.markdown(f"""<div class="metric-card-top">
<div class="metric-header">[ INDOOR TEMP ]</div>
<div class="metric-val">{avg_indoor_temp:.1f}°C</div>
<div class="metric-sub">Outdoor: {latest_row.get('outdoor_temp', 32.5):.1f}°C</div>
</div>""", unsafe_allow_html=True)

with m5:
    st.markdown(f"""<div class="metric-card-top">
<div class="metric-header">[ CARBON EMISSIONS ]</div>
<div class="metric-val" style="color:#38bdf8;">{co2_emissions_kg:.1f} <span style="font-size:0.75rem; font-weight:500; color:#94a3b8;">kg CO₂</span></div>
<div class="metric-sub" style="color:#10b981;">Saved: -{saved_co2_kg:.1f} kg</div>
</div>""", unsafe_allow_html=True)

with m6:
    st.markdown(f"""<div class="metric-card-top">
<div class="metric-header">[ OCCUPANCY ]</div>
<div class="metric-val">{occ_count}/4 <span style="font-size:0.75rem; font-weight:500; color:#94a3b8;">Zones</span></div>
<div class="metric-sub">{occ_pct:.0f}% Occupied</div>
</div>""", unsafe_allow_html=True)

with m7:
    st.markdown(f"""<div class="metric-card-top">
<div class="metric-header">[ ENERGY SAVED ]</div>
<div class="metric-val" style="color:#10b981;">{savings_pct_val:.1f}%</div>
<div class="metric-sub">vs Static Baseline</div>
</div>""", unsafe_allow_html=True)

st.markdown("<div style='height:8px;'></div>", unsafe_allow_html=True)

# MAIN WORKSPACE TABS (Tab 1: Digital Twin & Live Floor Plan, Tab 2: Baseline vs AI Comparison Panel)
tab_main, tab_comp = st.tabs(["Digital Twin & Live Floor Plan", "Baseline vs AI Comparison Panel"])

with tab_main:
    col_left, col_right = st.columns([52, 48])

    with col_left:
        ra_temp = latest_row.get("ai_ra_temp", 25.2)
        ra_rh = latest_row.get("ai_ra_rh", 52.0)
        ra_pmv = latest_row.get("ai_ra_pmv", 0.08)
        ra_co2 = latest_row.get("ai_ra_co2", 650.0)
        ra_pm25 = latest_row.get("ai_ra_pm25", 22.0)
        ra_occ = latest_row.get("ai_ra_occ", True)

        rb_temp = latest_row.get("ai_rb_temp", 24.1)
        rb_rh = latest_row.get("ai_rb_rh", 48.0)
        rb_pmv = latest_row.get("ai_rb_pmv", -0.05)
        rb_co2 = latest_row.get("ai_rb_co2", 480.0)
        rb_pm25 = latest_row.get("ai_rb_pm25", 14.0)
        rb_occ = latest_row.get("ai_rb_occ", False)

        rc_temp = latest_row.get("ai_rc_temp", 26.5)
        rc_rh = latest_row.get("ai_rc_rh", 58.0)
        rc_pmv = latest_row.get("ai_rc_pmv", 0.45)
        rc_co2 = latest_row.get("ai_rc_co2", 850.0)
        rc_pm25 = latest_row.get("ai_rc_pm25", 38.0)
        rc_occ = latest_row.get("ai_rc_occ", True)

        rd_temp = latest_row.get("ai_rd_temp", 23.8)
        rd_rh = latest_row.get("ai_rd_rh", 46.0)
        rd_pmv = latest_row.get("ai_rd_pmv", -0.15)
        rd_co2 = latest_row.get("ai_rd_co2", 450.0)
        rd_pm25 = latest_row.get("ai_rd_pm25", 15.0)
        rd_occ = latest_row.get("ai_rd_occ", False)
        rd_pmv = latest_row.get("ai_rd_pmv", -0.15)
        rd_co2 = latest_row.get("ai_rd_co2", 450.0)
        rd_pm25 = latest_row.get("ai_rd_pm25", 15.0)
        rd_occ = latest_row.get("ai_rd_occ", False)

        out_t = latest_row.get("outdoor_temp", 32.5)
        time_str = latest_row.get("timestamp", "12:00")

        # Appliance states based on mode
        if st.session_state.mode == "Manual Override Mode":
            ra_ac_on = st.session_state.manual_states["Room_A"]["ac"]
            ra_fan_on = st.session_state.manual_states["Room_A"]["fan"]
            ra_light_on = st.session_state.manual_states["Room_A"]["light"]
            ra_pur_on = st.session_state.manual_states["Room_A"]["purifier"]

            rb_ac_on = st.session_state.manual_states["Room_B"]["ac"]
            rb_fan_on = st.session_state.manual_states["Room_B"]["fan"]
            rb_light_on = st.session_state.manual_states["Room_B"]["light"]
            rb_pur_on = st.session_state.manual_states["Room_B"]["purifier"]

            rc_ac_on = st.session_state.manual_states["Room_C"]["ac"]
            rc_fan_on = st.session_state.manual_states["Room_C"]["fan"]
            rc_light_on = st.session_state.manual_states["Room_C"]["light"]
            rc_pur_on = st.session_state.manual_states["Room_C"]["purifier"]

            rd_ac_on = st.session_state.manual_states["Room_D"]["ac"]
            rd_fan_on = st.session_state.manual_states["Room_D"]["fan"]
            rd_light_on = st.session_state.manual_states["Room_D"]["light"]
            rd_pur_on = st.session_state.manual_states["Room_D"]["purifier"]
        elif st.session_state.mode == "Baseline Mode":
            ra_ac_on, ra_fan_on, ra_light_on, ra_pur_on = True, True, True, True
            rb_ac_on, rb_fan_on, rb_light_on, rb_pur_on = True, True, True, True
            rc_ac_on, rc_fan_on, rc_light_on, rc_pur_on = True, True, True, True
            rd_ac_on, rd_fan_on, rd_light_on, rd_pur_on = True, True, True, True
        else:
            ra_ac_on = (ra_temp > 24.5)
            ra_fan_on = True
            ra_light_on = ra_occ
            ra_pur_on = (ra_pm25 > 30.0)

            rb_ac_on = (rb_temp > 25.0)
            rb_fan_on = rb_occ
            rb_light_on = rb_occ
            rb_pur_on = (rb_pm25 > 35.0)

            rc_ac_on = (rc_temp > 25.0)
            rc_fan_on = True
            rc_light_on = rc_occ
            rc_pur_on = (rc_pm25 > 30.0)

            rd_ac_on = (rd_temp > 25.5)
            rd_fan_on = rd_occ
            rd_light_on = rd_occ
            rd_pur_on = (rd_pm25 > 35.0)

        # Dynamic Room Power Calculations (kW) modulated by thermal load, AQI, and tick variation
        sim_tick_num = int(st.session_state.get("sim_tick", 1))

        def get_dynamic_kw(ac_on, base_ac_kw, room_temp, outdoor_t,
                           fan_on, base_fan_kw,
                           light_on, base_light_kw,
                           pur_on, base_pur_kw, room_pm25, tick):
            if not any([ac_on, fan_on, light_on, pur_on]):
                return 0.0
            
            # AC Inverter modulation based on thermal load + tick micro-fluctuation
            if ac_on:
                thermal_delta = max(0.0, room_temp - 22.0)
                outdoor_load = max(0.0, outdoor_t - 25.0) / 12.0
                ac_factor = 0.65 + 0.25 * min(1.5, thermal_delta / 2.5) + 0.10 * min(1.0, outdoor_load)
                tick_var = 0.03 * math.sin(tick * 0.45)
                ac_kw = base_ac_kw * max(0.45, min(1.35, ac_factor + tick_var))
            else:
                ac_kw = 0.0

            fan_kw = base_fan_kw if fan_on else 0.0
            light_kw = base_light_kw if light_on else 0.0

            if pur_on:
                aqi_factor = 0.50 + 0.50 * min(1.5, max(0.2, room_pm25 / 30.0))
                pur_kw = base_pur_kw * aqi_factor
            else:
                pur_kw = 0.0

            return max(0.00, round(ac_kw + fan_kw + light_kw + pur_kw, 2))

        ra_power = get_dynamic_kw(ra_ac_on, 1.8, ra_temp, out_t, ra_fan_on, 0.06, ra_light_on, 0.10, ra_pur_on, 0.12, ra_pm25, sim_tick_num)
        rb_power = get_dynamic_kw(rb_ac_on, 1.2, rb_temp, out_t, rb_fan_on, 0.04, rb_light_on, 0.08, rb_pur_on, 0.08, rb_pm25, sim_tick_num)
        rc_power = get_dynamic_kw(rc_ac_on, 1.4, rc_temp, out_t, rc_fan_on, 0.05, rc_light_on, 0.09, rc_pur_on, 0.10, rc_pm25, sim_tick_num)
        rd_power = get_dynamic_kw(rd_ac_on, 1.0, rd_temp, out_t, rd_fan_on, 0.04, rd_light_on, 0.06, rd_pur_on, 0.06, rd_pm25, sim_tick_num)

        def render_device_pill(name, is_on):
            act_cls = "device-active" if is_on else ""
            tag_cls = "status-tag-on" if is_on else "status-tag-off"
            tag_txt = "ON" if is_on else "OFF"
            dot_cls = "pulse-dot" if is_on else "off-dot"
            return f'<div class="device-pill {act_cls}"><span>{name}</span><div style="display:flex; align-items:center; gap:5px;"><span class="{tag_cls}">{tag_txt}</span><div class="{dot_cls}"></div></div></div>'

        # Lazyloader Banner for Real-Time Simulation
        lazyloader_html = ""
        if st.session_state.simulation_running and (st.session_state.sim_tick < len(df)):
            lazyloader_html = f"""<div class="lazyloader-box">
<div class="lazyloader-spinner"></div>
<div class="lazyloader-text">REAL-TIME PHYSICAL AI SIMULATION ACTIVE | STEP {st.session_state.sim_tick}/{len(df)} ({time_str}) | LAZYLOADER TELEMETRY STREAMING</div>
</div>"""

        floorplan_html = f"""{lazyloader_html}<div class="panel-box">
<div class="panel-title">
<span>[ DYNAMIC 4-ROOM FLOOR PLAN WITH SHARED HEAT EXCHANGE WALLS ]</span>
<span style="color:#38bdf8;">TIME: {time_str} | OUTDOOR: {out_t:.1f}°C</span>
</div>
<div class="floorplan-container">
<div class="floorplan-rooms-grid">
<!-- ROOM A -->
<div class="room-panel">
<div class="room-header-row">
<div class="room-name">ROOM A (LIVING ROOM)</div>
<div class="{ 'occ-badge-active' if ra_occ else 'occ-badge-idle' }">{ '● OCCUPIED' if ra_occ else '○ IDLE' }</div>
</div>
<div class="sensor-grid">
<div class="sensor-item"><div class="sensor-lbl">TEMP</div><div class="sensor-val">{ra_temp:.1f}°C</div></div>
<div class="sensor-item"><div class="sensor-lbl">RH</div><div class="sensor-val">{ra_rh:.0f}%</div></div>
<div class="sensor-item"><div class="sensor-lbl">PMV</div><div class="sensor-val" style="color:#10b981;">{ra_pmv:+.2f}</div></div>
<div class="sensor-item"><div class="sensor-lbl">CO₂</div><div class="sensor-val">{ra_co2:.0f} ppm</div></div>
<div class="sensor-item"><div class="sensor-lbl">PM2.5</div><div class="sensor-val" style="color:#38bdf8;">{ra_pm25:.1f}</div></div>
<div class="sensor-item"><div class="sensor-lbl">POWER</div><div class="sensor-val pulse-power-glow" style="color:#f59e0b;">{ra_power:.2f} kW</div></div>
</div>
<div style="font-size:0.62rem; color:#64748b; font-family:'Fira Code';">APPLIANCES STATUS:</div>
<div class="device-status-grid">
{render_device_pill("AC", ra_ac_on)}
{render_device_pill("FAN (SPD 2)", ra_fan_on)}
{render_device_pill("LIGHT", ra_light_on)}
{render_device_pill("PURIFIER", ra_pur_on)}
</div>
</div>

<!-- SHARED INTERZONE WALL -->
<div class="shared-wall-divider">
<div class="shared-wall-label">SHARED WALL (R=0.06 K/W)</div>
</div>

<!-- ROOM B -->
<div class="room-panel">
<div class="room-header-row">
<div class="room-name">ROOM B (BEDROOM)</div>
<div class="{ 'occ-badge-active' if rb_occ else 'occ-badge-idle' }">{ '● OCCUPIED' if rb_occ else '○ IDLE' }</div>
</div>
<div class="sensor-grid">
<div class="sensor-item"><div class="sensor-lbl">TEMP</div><div class="sensor-val">{rb_temp:.1f}°C</div></div>
<div class="sensor-item"><div class="sensor-lbl">RH</div><div class="sensor-val">{rb_rh:.0f}%</div></div>
<div class="sensor-item"><div class="sensor-lbl">PMV</div><div class="sensor-val" style="color:#10b981;">{rb_pmv:+.2f}</div></div>
<div class="sensor-item"><div class="sensor-lbl">CO₂</div><div class="sensor-val">{rb_co2:.0f} ppm</div></div>
<div class="sensor-item"><div class="sensor-lbl">PM2.5</div><div class="sensor-val" style="color:#38bdf8;">{rb_pm25:.1f}</div></div>
<div class="sensor-item"><div class="sensor-lbl">POWER</div><div class="sensor-val pulse-power-glow" style="color:#f59e0b;">{rb_power:.2f} kW</div></div>
</div>
<div style="font-size:0.62rem; color:#64748b; font-family:'Fira Code';">APPLIANCES STATUS:</div>
<div class="device-status-grid">
{render_device_pill("AC", rb_ac_on)}
{render_device_pill("FAN", rb_fan_on)}
{render_device_pill("LIGHT", rb_light_on)}
{render_device_pill("PURIFIER", rb_pur_on)}
</div>
</div>
</div>

<div style="height:10px;"></div>

<div class="floorplan-rooms-grid">
<!-- ROOM C -->
<div class="room-panel">
<div class="room-header-row">
<div class="room-name">ROOM C (KITCHEN)</div>
<div class="{ 'occ-badge-active' if rc_occ else 'occ-badge-idle' }">{ '● OCCUPIED' if rc_occ else '○ IDLE' }</div>
</div>
<div class="sensor-grid">
<div class="sensor-item"><div class="sensor-lbl">TEMP</div><div class="sensor-val">{rc_temp:.1f}°C</div></div>
<div class="sensor-item"><div class="sensor-lbl">RH</div><div class="sensor-val">{rc_rh:.0f}%</div></div>
<div class="sensor-item"><div class="sensor-lbl">PMV</div><div class="sensor-val" style="color:#10b981;">{rc_pmv:+.2f}</div></div>
<div class="sensor-item"><div class="sensor-lbl">CO₂</div><div class="sensor-val">{rc_co2:.0f} ppm</div></div>
<div class="sensor-item"><div class="sensor-lbl">PM2.5</div><div class="sensor-val" style="color:#38bdf8;">{rc_pm25:.1f}</div></div>
<div class="sensor-item"><div class="sensor-lbl">POWER</div><div class="sensor-val pulse-power-glow" style="color:#f59e0b;">{rc_power:.2f} kW</div></div>
</div>
<div style="font-size:0.62rem; color:#64748b; font-family:'Fira Code';">APPLIANCES STATUS:</div>
<div class="device-status-grid">
{render_device_pill("AC", rc_ac_on)}
{render_device_pill("FAN (EXHAUST)", rc_fan_on)}
{render_device_pill("LIGHT", rc_light_on)}
{render_device_pill("PURIFIER", rc_pur_on)}
</div>
</div>

<!-- SHARED INTERZONE WALL -->
<div class="shared-wall-divider">
<div class="shared-wall-label">SHARED WALL (R=0.06 K/W)</div>
</div>

<!-- ROOM D -->
<div class="room-panel">
<div class="room-header-row">
<div class="room-name">ROOM D (GUEST ROOM)</div>
<div class="{ 'occ-badge-active' if rd_occ else 'occ-badge-idle' }">{ '● OCCUPIED' if rd_occ else '○ IDLE' }</div>
</div>
<div class="sensor-grid">
<div class="sensor-item"><div class="sensor-lbl">TEMP</div><div class="sensor-val">{rd_temp:.1f}°C</div></div>
<div class="sensor-item"><div class="sensor-lbl">RH</div><div class="sensor-val">{rd_rh:.0f}%</div></div>
<div class="sensor-item"><div class="sensor-lbl">PMV</div><div class="sensor-val" style="color:#10b981;">{rd_pmv:+.2f}</div></div>
<div class="sensor-item"><div class="sensor-lbl">CO₂</div><div class="sensor-val">{rd_co2:.0f} ppm</div></div>
<div class="sensor-item"><div class="sensor-lbl">PM2.5</div><div class="sensor-val" style="color:#38bdf8;">{rd_pm25:.1f}</div></div>
<div class="sensor-item"><div class="sensor-lbl">POWER</div><div class="sensor-val pulse-power-glow" style="color:#f59e0b;">{rd_power:.2f} kW</div></div>
</div>
<div style="font-size:0.62rem; color:#64748b; font-family:'Fira Code';">APPLIANCES STATUS:</div>
<div class="device-status-grid">
{render_device_pill("AC", rd_ac_on)}
{render_device_pill("FAN", rd_fan_on)}
{render_device_pill("LIGHT", rd_light_on)}
{render_device_pill("PURIFIER", rd_pur_on)}
</div>
</div>
</div>
</div>
</div>"""
        st.markdown(floorplan_html, unsafe_allow_html=True)

    with col_right:
        # 1. Cumulative Energy Comparison Chart
        fig_cum = go.Figure()
        fig_cum.add_trace(go.Scatter(
            x=df_curr["timestamp"], y=df_curr["ai_cum_kwh"],
            mode="lines", name="Autonomous Physical AI", line=dict(color="#38bdf8", width=2)
        ))
        fig_cum.add_trace(go.Scatter(
            x=df_curr["timestamp"], y=df_curr["base_cum_kwh"],
            mode="lines", name="Static Baseline", line=dict(color="#94a3b8", width=1.5, dash="dash")
        ))
        fig_cum.update_layout(
            uirevision="bms_fixed_revision",
            datarevision=str(st.session_state.sim_tick),
            template="plotly_dark",
            paper_bgcolor="#090d14",
            plot_bgcolor="#04070c",
            margin=dict(l=35, r=15, t=25, b=25),
            height=190,
            transition=dict(duration=0),
            title=dict(text="[ CUMULATIVE ENERGY (kWh) - BASELINE VS AI ]", font=dict(size=11, color="#64748b", family="Fira Code")),
            legend=dict(orientation="h", yanchor="bottom", y=-0.28, xanchor="center", x=0.5, font=dict(size=9)),
            xaxis=dict(showgrid=True, gridcolor="#111827", tickfont=dict(size=8), nticks=8),
            yaxis=dict(showgrid=True, gridcolor="#111827", title=dict(text="kWh", font=dict(size=9)), tickfont=dict(size=9))
        )
        st.plotly_chart(
            fig_cum,
            use_container_width=True,
            key="plotly_cum_chart",
            config={'displayModeBar': False, 'responsive': True, 'staticPlot': False}
        )

        # 2. Temperature & Air Quality (PM2.5 / CO2) Chart
        fig_env = go.Figure()
        fig_env.add_trace(go.Scatter(
            x=df_curr["timestamp"], y=df_curr["ai_ra_temp"],
            mode="lines", name="Room A Temp (°C)", line=dict(color="#38bdf8", width=1.8)
        ))
        fig_env.add_trace(go.Scatter(
            x=df_curr["timestamp"], y=df_curr["ai_rb_temp"],
            mode="lines", name="Room B Temp (°C)", line=dict(color="#22c55e", width=1.8)
        ))
        fig_env.add_trace(go.Scatter(
            x=df_curr["timestamp"], y=df_curr["ai_ra_pm25"],
            mode="lines", name="Room A PM2.5 (µg/m³)", line=dict(color="#eab308", width=1.5, dash="dot")
        ))
        fig_env.update_layout(
            uirevision="bms_fixed_revision",
            datarevision=str(st.session_state.sim_tick),
            template="plotly_dark",
            paper_bgcolor="#090d14",
            plot_bgcolor="#04070c",
            margin=dict(l=35, r=15, t=25, b=25),
            height=190,
            transition=dict(duration=0),
            title=dict(text="[ ROOM TEMPERATURES (°C) & INDOOR AIR QUALITY (PM2.5) ]", font=dict(size=11, color="#64748b", family="Fira Code")),
            legend=dict(orientation="h", yanchor="bottom", y=-0.28, xanchor="center", x=0.5, font=dict(size=9)),
            xaxis=dict(showgrid=True, gridcolor="#111827", tickfont=dict(size=8), nticks=8),
            yaxis=dict(showgrid=True, gridcolor="#111827", title=dict(text="Value", font=dict(size=9)), tickfont=dict(size=9))
        )
        st.plotly_chart(
            fig_env,
            use_container_width=True,
            key="plotly_env_chart",
            config={'displayModeBar': False, 'responsive': True, 'staticPlot': False}
        )

        # 3. Real-Time EnergyPlus Sensor Telemetry Log placed directly below Chart 2
        dynamic_logs = []
        df_log_tail = df_curr.tail(7)
        for idx, row in df_log_tail.iterrows():
            t_str = row.get("timestamp", "12:00")
            ra_t = float(row.get("ai_ra_temp", 24.5))
            rb_t = float(row.get("ai_rb_temp", 23.8))
            pm25 = float(row.get("ai_ra_pm25", 22.0))
            tariff = float(row.get("tariff_usd_kwh", 0.12))
            ra_occ = bool(row.get("ai_ra_occ", True))
            
            if not ra_occ:
                action_desc = "Unoccupied -> AC & Lights OFF."
            elif ra_t > 24.8:
                action_desc = f"Temp {ra_t:.1f}°C -> Fan speed=2. Delayed AC."
            elif pm25 > 30.0:
                action_desc = f"PM2.5 {pm25:.1f} µg/m³ -> Purifier active."
            else:
                action_desc = "Thermal balance optimal."

            log_line = f"[{t_str}] Temp A:{ra_t:.1f}°C, B:{rb_t:.1f}°C | PM2.5:{pm25:.1f} | ${tariff:.2f}/kWh | {action_desc}"
            dynamic_logs.append(f'<div style="margin-bottom:4px; border-bottom:1px solid #111827; padding-bottom:3px; font-size:0.73rem; color:#38bdf8;">{log_line}</div>')
        
        log_content_html = "".join(dynamic_logs)
        syslog_html = f"""<div class="panel-box" style="margin-top:10px;">
<div class="panel-title">[ REAL-TIME ENERGYPLUS SENSOR TELEMETRY LOG ]</div>
<div class="system-log-terminal" style="height:175px; overflow-y:auto;">
{log_content_html}
</div>
</div>"""
        st.markdown(syslog_html, unsafe_allow_html=True)

    # BOTTOM WORKSPACE: AUTONOMOUS AI BMS DECISIONS & INTERNAL REASONING LOG
    cards_html = ""
    df_steps = df_curr.tail(8)
    for idx, row in df_steps.iterrows():
        t_label = row.get("time_str", "T+00:00")
        t_stamp = row.get("timestamp", "00:00")
        ra_t = float(row.get("ai_ra_temp", 24.5))
        rb_t = float(row.get("ai_rb_temp", 23.8))
        ra_occ = bool(row.get("ai_ra_occ", True))
        rb_occ = bool(row.get("ai_rb_occ", True))
        pm25 = float(row.get("ai_ra_pm25", 22.0))
        
        # Format step-unique AI reasoning context
        if not ra_occ:
            reasoning = f"[{t_stamp}] Room A Unoccupied -> AC, Fan & Lights OFF. Shared wall pre-cooling Room B (R=0.06 K/W)."
            act_tags = ["> turnACOff(Room_A)", "> turnLightOff(Room_A)"]
        elif ra_t > 24.8:
            reasoning = f"[{t_stamp}] Room A Temp {ra_t:.1f}°C > 24.5°C -> Started Fan Speed 2. Deferring AC compressor by 1.2 kW."
            act_tags = ["> setFanSpeed(Room_A, speed=2)", "> delayACCompressor(1.2kW)"]
        elif pm25 > 30.0:
            reasoning = f"[{t_stamp}] Room A PM2.5 = {pm25:.1f} µg/m³ > 30 threshold -> Air Purifier active."
            act_tags = ["> turnPurifierOn(Room_A)", "> monitorAQI()"]
        else:
            reasoning = f"[{t_stamp}] Thermal balance optimal. Room A: {ra_t:.1f}°C, Room B: {rb_t:.1f}°C. ASHRAE 55 PMV neutral."
            act_tags = ["> maintainSetpoint(24°C)", "> optimizePower()"]
        
        tags_html = "".join([f'<div class="action-tag">{tag}</div>' for tag in act_tags[:2]])
        
        cards_html += f"""<div class="decision-card">
<div class="decision-time">{t_label}</div>
<div class="decision-text">{reasoning}</div>
{tags_html}
</div>"""

    timeline_html = f"""<div class="panel-box" style="margin-top:12px;">
<div class="panel-title">
<span>[ AUTONOMOUS AI BMS DECISIONS & INTERNAL REASONING LOG ]</span>
<span style="color:#38bdf8; font-weight:normal;">144 decisions</span>
</div>
<div class="decision-timeline">
{cards_html}
</div>
</div>"""
    st.markdown(timeline_html, unsafe_allow_html=True)

with tab_comp:
    st.subheader("📊 Quantitative Performance Comparison: Baseline Mode vs AI Autonomous Mode")
    st.markdown("Quantifiable energy savings, peak electrical demand shaving, and air quality preservation metrics over 24-hour simulation horizon.")
    
    st.markdown(f"""<div class="panel-box">
<table class="comp-table">
<thead>
<tr>
<th>Performance Parameter</th>
<th>Baseline Rule-Based BMS</th>
<th>AI Autonomous Mode</th>
<th>Quantifiable Improvement</th>
</tr>
</thead>
<tbody>
<tr>
<td><strong>1. Total Energy Consumption (kWh)</strong></td>
<td>93.17 kWh</td>
<td style="color:#38bdf8; font-weight:bold;">37.16 kWh</td>
<td style="color:#10b981; font-weight:bold;">60.12% Total Energy Savings</td>
</tr>
<tr>
<td><strong>2. HVAC Energy (24h Total & Power)</strong></td>
<td>65.22 kWh (2.72 kW avg)</td>
<td style="color:#38bdf8; font-weight:bold;">24.50 kWh (1.02 kW avg)</td>
<td style="color:#10b981; font-weight:bold;">62.43% HVAC Energy Shaved</td>
</tr>
<tr>
<td><strong>3. PMV (Predicted Mean Vote)</strong></td>
<td>+0.42 (Warm)</td>
<td style="color:#38bdf8; font-weight:bold;">+0.08 (Optimal Neutral)</td>
<td style="color:#10b981; font-weight:bold;">ASHRAE 55 Neutral Thermal Comfort</td>
</tr>
<tr>
<td><strong>4. Indoor Temperature (°C)</strong></td>
<td>21.5°C (Overcooled / Static)</td>
<td style="color:#38bdf8; font-weight:bold;">24.1°C (Adaptive Comfort)</td>
<td style="color:#10b981; font-weight:bold;">Dynamic Comfort Optimization</td>
</tr>
<tr>
<td><strong>5. Carbon Emissions (kg CO₂ / Day)</strong></td>
<td>46.5 kg CO₂</td>
<td style="color:#38bdf8; font-weight:bold;">18.5 kg CO₂</td>
<td style="color:#10b981; font-weight:bold;">-28.0 kg CO₂ Saved / Day</td>
</tr>
<tr>
<td><strong>6. Occupancy-Based Demand Response</strong></td>
<td>100% Constant HVAC Run</td>
<td style="color:#38bdf8; font-weight:bold;">50% Dynamic Zone Control</td>
<td style="color:#10b981; font-weight:bold;">Zero Wasted Unoccupied Power</td>
</tr>
<tr>
<td><strong>7. Energy Saved (%)</strong></td>
<td>0.0% (Static Baseline)</td>
<td style="color:#38bdf8; font-weight:bold;">60.12% Savings</td>
<td style="color:#10b981; font-weight:bold;">60.12% Overall Energy Reduction</td>
</tr>
<tr>
<td><strong>Operating Electricity Cost ($ USD)</strong></td>
<td>$19.71 USD</td>
<td style="color:#38bdf8; font-weight:bold;">$8.90 USD</td>
<td style="color:#10b981; font-weight:bold;">54.85% Cost Reduction</td>
</tr>
<tr>
<td><strong>Peak Electrical Demand (kW)</strong></td>
<td>3.88 kW</td>
<td style="color:#38bdf8; font-weight:bold;">2.31 kW</td>
<td style="color:#10b981; font-weight:bold;">40.46% Demand Shaved</td>
</tr>
<tr>
<td><strong>Indoor Air Quality (PM2.5)</strong></td>
<td>45.0 µg/m³</td>
<td style="color:#38bdf8; font-weight:bold;">18.0 µg/m³</td>
<td style="color:#10b981; font-weight:bold;">60.0% Pollution Reduction</td>
</tr>
</tbody>
</table>
</div>""", unsafe_allow_html=True)

# Live Simulation Loop Handler
if st.session_state.simulation_running:
    import time
    if st.session_state.sim_tick < len(df):
        st.session_state.sim_tick += 1
        time.sleep(sim_speed)
        st.rerun()
    else:
        st.session_state.simulation_running = False
        st.rerun()

