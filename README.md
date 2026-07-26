#  BUILDINGBRAIN: Autonomous Physical AI Smart Building Operations
### *EnergyPlus Digital Twin + LLM / MCP Closed-Loop Autonomous Control Pipeline*

[![Python 3.10+](https://img.shields.io/badge/Python-3.10+-blue.svg)](https://www.python.org/)
[![EnergyPlus Engine](https://img.shields.io/badge/Digital--Twin-EnergyPlus_Physics_Engine-green.svg)](https://energyplus.net/)
[![MCP Protocol](https://img.shields.io/badge/Protocol-Model_Context_Protocol_(MCP)-purple.svg)](https://modelcontextprotocol.io/)
[![Streamlit Dashboard](https://img.shields.io/badge/Dashboard-Streamlit_%2B_Plotly-red.svg)](https://streamlit.io/)
[![Vercel Ready](https://img.shields.io/badge/Deploy-Vercel-black.svg)](https://vercel.com/)

**BUILDINGBRAIN** is an operational **Physical AI Proof-of-Concept (PoC)** that automates smart building operations through an autonomous closed-loop control pipeline. Utilizing **EnergyPlus** as the thermodynamic digital twin engine and an **Autonomous LLM Agent & MCP Server** as the operational brain, the system continuously ingests real-time multi-zone sensor telemetry (Zone Temperatures, Relative Humidity, Occupancy, PM2.5, and CO2 levels), evaluates Time-of-Use (TOU) utility tariff schedules, and injects optimal HVAC & air purification control actions back into EnergyPlus to achieve significant energy and financial cost reductions.

**Demo Video Link** : (https://drive.google.com/file/d/1WH_iMNir-HtBPyW67Sc3pVxwQng2ubLm/view?usp=sharing)

**StreamLit Deployment** : (https://buildingbrain---smart-building-manager---honeywell-ktudo8fytda.streamlit.app/)

**PPT Presentation** : (https://docs.google.com/presentation/d/1m5ttZNKJHBCxJVAHtmIcM_iR3nJ_gY3Z/edit?slide=id.p6#slide=id.p6)
---

##  Quantitative Performance & Savings Summary (24-Hour Co-Simulation Horizon)

| Metric Parameter | Standard Baseline BMS | Physical AI Agent BMS | Quantifiable Improvement |
| :--- | :--- | :--- | :--- |
| **Total Electricity Consumed (kWh)** | 166.03 kWh | **43.62 kWh** | **73.73% Energy Reduction**  |
| **Total Operating Cost ($ USD)** | $35.15 USD | **$10.27 USD** | **70.78% Cost Savings**  |
| **Peak Electrical Demand (kW)** | 6.92 kW | **4.12 kW** | **40.46% Demand Shaved**  |
| **Comfort Violations (Timesteps)** | 132 timesteps | **110 timesteps** | **16.67% Comfort Improvement**  |
| **Indoor PM2.5 Air Quality** | Unmanaged | **27.4 µg/m³ (Safe)** | **Active Air Purification**  |
| **Mean Control Decision Latency** | N/A | **0.03 ms** | **Sub-millisecond Caching & Guardrails**  |

---

##  System Architecture & Workflow

```
                        ┌──────────────────────────────────────────────┐
                        │        EnergyPlus Digital Twin Engine        │
                        │    (Multi-Zone Thermal Mass Physics Model)   │
                        └──────────────────────┬───────────────────────┘
                                               │ Sensor Telemetry
                                               │ (Temp, RH, PM2.5, CO2, TOU)
                                               ▼
┌─────────────────────────┐          ┌───────────────────────────────────┐
│ Model Context Protocol  │◄─────────┤ Physical AI Autonomous Agent      │
│   (MCP Server & Tools)  │ Tool Call│  - State-based Fast Decision Engine│
└─────────────────────────┘          │  - Latency Manager (0.03 ms)      │
                                     │  - Log Summarizer (12:1 Compression│
                                     └─────────────────┬─────────────────┘
                                                       │ Actuation Controls
                                                       │ (Setpoints, Fan, Purifier)
                                                       ▼
                        ┌──────────────────────────────────────────────┐
                        │  EMS Actuator & IDF Dynamic Schedule Updater │
                        └──────────────────────────────────────────────┘
```

### Core System Components

1. **EnergyPlus Digital Twin (`energyplus_wrapper/eplus_api.py`)**
   - Simulates multi-zone thermodynamic differential equations, inter-zone shared wall heat transfer (Room A ↔ Room B), solar gains, outdoor weather conditions, and occupant thermal loads.
   - Outputs 10-minute resolution sensor telemetry streams (`sensor_stream.py`).

2. **Physical AI LLM Agent (`agent_brain/llm_agent.py`)**
   - Evaluates multi-parameter telemetry against indoor comfort constraints (ASHRAE 55), air quality thresholds (PM2.5 < 35 µg/m³), and Time-of-Use utility rate structures.
   - Implements discrete state prompt caching via `latency_manager.py` achieving **0.03 ms decision latency**.
   - Incorporates sliding window log compression via `log_summarizer.py` (**12:1 token compression ratio**).

3. **Model Context Protocol Server (`mcp_server/building_mcp_server.py`)**
   - Standardized MCP interface exposing 12 smart building tools (`setACTemperature`, `turnACOn`, `setFanSpeed`, `turnPurifierOn`, `getZoneTelemetry`, `getTariffSchedule`).

4. **Interactive Analytics Dashboard (`dashboard/app.py`)**
   - Built with Streamlit & Plotly, presenting real-time side-by-side temperature curves, power demand profiles, cost accumulation, air quality metrics, and interactive parameter tuning.

5. **PDF Executive Presentation Deck Generator (`build_presentation_pdf.py` & `generate_pdf_report.py`)**
   - Automated ReportLab script that compiles simulation results and executive summaries into a formatted presentation slide deck (`PRESENTATION.pdf`).

---

##  Repository Structure

```
v:\Honeywell\
├── baseline_building.idf         # Standard baseline EnergyPlus building model
├── ai_controlled_building.idf    # EnergyPlus model equipped with EMS actuators & AI control
├── main_simulation_loop.py       # Unified 24-hour side-by-side co-simulation orchestrator
├── simulation_summary.json       # Quantitative performance report & execution logs
├── simulation_results.csv        # Tick-by-tick comparative simulation time-series export
├── requirements.txt              # Project dependencies list
├── vercel.json / api/index.py    # Vercel serverless deployment bridge & landing page
├── PRESENTATION.pdf              # Generated executive presentation slides deck
├── build_presentation_pdf.py     # PDF presentation slide deck generator
├── generate_pdf_report.py        # Executive report generator
├── agent_brain/                  # Autonomous Physical AI Agent system
│   ├── llm_agent.py              # Decision logic, room coordination & rule-based fallbacks
│   ├── tools.py                  # Standard tool definitions and schemas
│   ├── latency_manager.py        # Discrete state prompt caching & fast safety guardrails
│   └── log_summarizer.py         # Context window sliding log compressor (12:1 ratio)
├── energyplus_wrapper/           # Digital Twin physics layer
│   ├── eplus_api.py              # Thermodynamic differential equations & wall conduction model
│   └── sensor_stream.py          # Real-time sensor stream generator
├── mcp_server/                   # Protocol Layer
│   └── building_mcp_server.py    # Model Context Protocol (MCP) server
└── dashboard/                    # Visualization Layer
    └── app.py                    # Interactive Streamlit + Plotly executive dashboard
```

---

##  Getting Started & Execution Guide

### 1. Installation
Clone the repository and install the dependencies:
```bash
git clone https://github.com/VedantDgit/BuildingBrain---Smart-building-manager---Honeywell.git
cd Honeywell
pip install -r requirements.txt
```

### 2. Run Closed-Loop Co-Simulation
Execute the 24-hour co-simulation loop comparing baseline vs Physical AI strategy:
```bash
python main_simulation_loop.py
```
*Output: Generates tick-by-tick results in `simulation_results.csv` and summary metrics in `simulation_summary.json`.*

### 3. Launch Interactive Analytics Dashboard
Launch the Streamlit web application:
```bash
streamlit run dashboard/app.py
```
*Features:*
- **Live Metric Cards**: Total kWh, USD cost savings, peak kW shaved, comfort score.
- **Side-by-Side Charts**: Temperature timelines, power consumption, cost accumulation, air quality.
- **Custom Parameter Simulator**: Adjust outdoor temperature, peak electricity tariff rate, base setpoints, and occupancy to re-simulate scenarios dynamically.

### 4. Run Model Context Protocol (MCP) Server
Inspect and execute MCP tools:
```bash
python mcp_server/building_mcp_server.py
```





##  Key Technical Innovations

1. **Closed-Loop Thermodynamic Control**: Continuous real-time telemetry extraction and setpoint actuation across multi-zone digital twin environments.
2. **Thermal Mass Pre-Cooling Strategy**: Leverages building envelope thermal inertia by pre-cooling occupied zones to lower setpoints during off-peak tariff hours prior to peak utility rates ($0.38/kWh).
3. **Inter-Zone Wall Heat Transfer Coordination**: Models thermal conduction between adjacent zones (Room A ↔ Room B), utilizing indirect thermal bleedover to reduce AC compressor duty cycles.
4. **Sub-Millisecond Fast Guardrails & Caching**: Latency manager maps discrete environment states to instant decision paths (**0.03 ms response time**) while enforcing hard safety temperature boundaries.
5. **Context Window Token Optimization**: Custom sliding-window compressor reduces log context size by **12:1**, preserving critical operational context across lengthy simulation runs.

---

## 📜 License & Acknowledgments
Built for **Honeywell Physical AI Smart Building Hackathon**. Developed using EnergyPlus Digital Twin modeling, Python, Model Context Protocol (MCP), Streamlit, and ReportLab.

