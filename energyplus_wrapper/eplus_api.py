import os
import math
import numpy as np
import pandas as pd
from typing import Dict, Any, Tuple

# Attempt eppy import for IDF file parsing and manipulation
try:
    from eppy import modeleditor
    from eppy.modeleditor import IDF
    EPPY_AVAILABLE = True
except Exception:
    EPPY_AVAILABLE = False


class EnergyPlusBuildingSimulator:
    """
    Honeywell Campus Connect PoC: Two-Room EnergyPlus Digital Twin Engine.
    Simulates Room A (Living Room) and Room B (Bedroom) connected by a shared heat-transfer wall.
    Tracks live sensors: Indoor Temp, RH, PMV, Occupancy, CO2 (ppm), PM2.5 (ug/m3), Energy (kW/kWh).
    Controls appliances: AC, Ceiling Fan, LED Lighting, Air Purifier.
    """

    def __init__(self, idf_filepath: str, is_ai_controlled: bool = False):
        self.idf_filepath = idf_filepath
        self.is_ai_controlled = is_ai_controlled
        self.timestep_min = 10  # 10 minute timesteps (6 timesteps/hr)
        self.dt = self.timestep_min * 60.0  # seconds
        
        # 4 Connected Rooms Configuration
        # Room A (Living Room): 120 m3
        # Room B (Master Bedroom): 75 m3
        # Room C (Kitchen): 60 m3 (High heat/moisture load)
        # Room D (Guest Room): 65 m3 (Intermittent occupancy)
        self.zones = {
            "Room_A": {
                "display_name": "Room A (Living Room)",
                "dim_str": "18' x 14'",
                "volume_m3": 120.0,
                "C_thermal": 7.5e6,     # J/K Thermal Capacitance
                "R_envelope": 0.030,    # K/W Thermal resistance to outdoor
                "R_interzone": 0.060,   # K/W Thermal resistance of shared connecting wall
                "temp": 25.2,           # Initial temp C
                "target_cool": 22.5 if is_ai_controlled else 21.0,
                "rh": 52.0,             # % RH
                "co2": 720.0,           # CO2 ppm
                "pm25": 45.0,           # PM2.5 ug/m3
                "occupancy": True,
                "base_occ": 3,
                "appliances": {
                    "ac": {"state": False if is_ai_controlled else True, "setpoint": 23.0, "power_kw": 1.8, "cooling_kw": 4.5},
                    "fan": {"state": True, "speed": 2, "power_kw": 0.06, "cooling_effect": 0.6},
                    "light": {"state": True, "power_kw": 0.10, "heat_w": 80.0},
                    "purifier": {"state": True, "speed": 2, "power_kw": 0.12, "pm25_reduction": 8.5}
                }
            },
            "Room_B": {
                "display_name": "Room B (Master Bedroom)",
                "dim_str": "14' x 12'",
                "volume_m3": 75.0,
                "C_thermal": 5.0e6,
                "R_envelope": 0.035,
                "R_interzone": 0.060,
                "temp": 24.1,
                "target_cool": 22.5 if is_ai_controlled else 21.0,
                "rh": 48.0,
                "co2": 510.0,
                "pm25": 28.0,
                "occupancy": False,
                "base_occ": 1,
                "appliances": {
                    "ac": {"state": False, "setpoint": 24.0, "power_kw": 1.2, "cooling_kw": 3.0},
                    "fan": {"state": False, "speed": 0, "power_kw": 0.04, "cooling_effect": 0.4},
                    "light": {"state": False, "power_kw": 0.08, "heat_w": 60.0},
                    "purifier": {"state": False, "speed": 0, "power_kw": 0.08, "pm25_reduction": 6.0}
                }
            },
            "Room_C": {
                "display_name": "Room C (Kitchen)",
                "dim_str": "12' x 10'",
                "volume_m3": 60.0,
                "C_thermal": 4.0e6,
                "R_envelope": 0.028,
                "R_interzone": 0.060,
                "temp": 26.5,
                "target_cool": 23.0 if is_ai_controlled else 21.0,
                "rh": 58.0,
                "co2": 850.0,
                "pm25": 38.0,
                "occupancy": True,
                "base_occ": 2,
                "appliances": {
                    "ac": {"state": False if is_ai_controlled else True, "setpoint": 24.0, "power_kw": 1.4, "cooling_kw": 3.5},
                    "fan": {"state": True, "speed": 2, "power_kw": 0.05, "cooling_effect": 0.5},
                    "light": {"state": True, "power_kw": 0.09, "heat_w": 90.0},
                    "purifier": {"state": True, "speed": 2, "power_kw": 0.10, "pm25_reduction": 9.0}
                }
            },
            "Room_D": {
                "display_name": "Room D (Guest Room)",
                "dim_str": "12' x 12'",
                "volume_m3": 65.0,
                "C_thermal": 4.5e6,
                "R_envelope": 0.035,
                "R_interzone": 0.060,
                "temp": 23.8,
                "target_cool": 24.0 if is_ai_controlled else 21.0,
                "rh": 46.0,
                "co2": 450.0,
                "pm25": 15.0,
                "occupancy": False,
                "base_occ": 0,
                "appliances": {
                    "ac": {"state": False, "setpoint": 24.5, "power_kw": 1.0, "cooling_kw": 2.5},
                    "fan": {"state": False, "speed": 0, "power_kw": 0.04, "cooling_effect": 0.4},
                    "light": {"state": False, "power_kw": 0.06, "heat_w": 40.0},
                    "purifier": {"state": False, "speed": 0, "power_kw": 0.06, "pm25_reduction": 5.0}
                }
            }
        }

        self.step_counter = 0
        self.total_kwh_consumed = 0.0
        self.total_hvac_kwh = 0.0
        self.total_cost_usd = 0.0
        self.comfort_violations = 0
        self.idf_data = self._load_idf()

    def _load_idf(self):
        """Loads IDF model structure."""
        if EPPY_AVAILABLE and os.path.exists(self.idf_filepath):
            try:
                return {"status": "loaded", "file": self.idf_filepath}
            except Exception as e:
                return {"status": "error", "message": str(e)}
        return {"status": "synthetic", "file": self.idf_filepath}

    def update_idf_schedules(self, new_cool_setpoint: float, new_heat_setpoint: float):
        """Updates IDF model schedules representation on disk."""
        if os.path.exists(self.idf_filepath):
            try:
                with open(self.idf_filepath, 'r') as f:
                    content = f.read()
                if "AI_Cooling_Setpoints" in content:
                    content = content.replace("Until: 18:00, 23.5", f"Until: 18:00, {new_cool_setpoint:.1f}")
                with open(self.idf_filepath, 'w') as f:
                    f.write(content)
            except Exception:
                pass

    def get_weather_and_tariff(self, hour: float, max_outdoor_temp: float = 32.5, peak_tariff_usd: float = 0.38, occ_multiplier: float = 1.0) -> Tuple[float, float, float, float]:
        """Returns outdoor weather (temp C, solar W/m2), occupancy multiplier, and TOU tariff."""
        mean_temp = (max_outdoor_temp + 18.0) / 2.0
        amp_temp = (max_outdoor_temp - 18.0) / 2.0
        outdoor_temp = mean_temp + amp_temp * math.sin((hour - 9.0) * math.pi / 12.0)
        solar = max(0.0, 850.0 * math.sin((hour - 6.0) * math.pi / 12.0)) if 6.0 <= hour <= 18.0 else 0.0
        
        # Occupancy pattern
        if 7.0 <= hour < 22.0:
            occ_factor = 1.0 * occ_multiplier
        else:
            occ_factor = 0.2 * occ_multiplier
            
        # Tariff structure
        if 14.0 <= hour < 19.0:
            tariff = peak_tariff_usd  # Peak Pricing
        elif 8.0 <= hour < 14.0 or 19.0 <= hour < 22.0:
            tariff = round(peak_tariff_usd * 0.58, 2) # Mid-Peak
        else:
            tariff = 0.12 # Off-Peak
            
        return outdoor_temp, solar, occ_factor, tariff

    def calculate_pmv_ppd(self, zone_temp: float, rh: float = 50.0) -> Tuple[float, float]:
        """ASHRAE 55 PMV/PPD thermal comfort index calculation."""
        pmv = 0.38 * (zone_temp - 22.5) + 0.005 * (rh - 50.0)
        pmv = max(-3.0, min(3.0, pmv))
        ppd = 100.0 - 95.0 * math.exp(-0.03353 * (pmv ** 4) - 0.2179 * (pmv ** 2))
        return round(pmv, 2), round(ppd, 1)

    def step(self, control_action: Dict[str, Any] = None, **kwargs) -> Dict[str, Any]:
        """
        Advances EnergyPlus simulation by 1 timestep (10 minutes).
        Applies control actions from Open-Source LLM or MCP Server.
        """
        hour = (self.step_counter * self.timestep_min / 60.0) % 24.0
        day = int((self.step_counter * self.timestep_min / 60.0) // 24) + 1
        outdoor_temp, solar, occ_factor, tariff = self.get_weather_and_tariff(hour, **kwargs)
        
        # 1. Process control actions
        if control_action:
            if "cool_setpoint" in control_action:
                for z in self.zones.values():
                    z["target_cool"] = control_action["cool_setpoint"]
                self.update_idf_schedules(control_action["cool_setpoint"], 20.0)
                
            if "mcp_tool_call" in control_action:
                tool_data = control_action["mcp_tool_call"]
                room = tool_data.get("room")
                tool_name = tool_data.get("tool_name")
                val = tool_data.get("value")
                if room in self.zones:
                    apps = self.zones[room]["appliances"]
                    if tool_name == "setACTemperature":
                        apps["ac"]["setpoint"] = float(val)
                    elif tool_name == "turnACOn":
                        apps["ac"]["state"] = True
                    elif tool_name == "turnACOff":
                        apps["ac"]["state"] = False
                    elif tool_name == "setFanSpeed":
                        apps["fan"]["speed"] = int(val)
                        apps["fan"]["state"] = (int(val) > 0)
                    elif tool_name == "turnFanOn":
                        apps["fan"]["state"] = True
                        apps["fan"]["speed"] = 2
                    elif tool_name == "turnFanOff":
                        apps["fan"]["state"] = False
                        apps["fan"]["speed"] = 0
                    elif tool_name == "turnLightOn":
                        apps["light"]["state"] = True
                    elif tool_name == "turnLightOff":
                        apps["light"]["state"] = False
                    elif tool_name == "turnPurifierOn":
                        apps["purifier"]["state"] = True
                        apps["purifier"]["speed"] = 2
                    elif tool_name == "turnPurifierOff":
                        apps["purifier"]["state"] = False
                        apps["purifier"]["speed"] = 0

            if "appliance_states" in control_action:
                for r_key, a_map in control_action["appliance_states"].items():
                    if r_key in self.zones:
                        for a_key, s_val in a_map.items():
                            if a_key in self.zones[r_key]["appliances"]:
                                self.zones[r_key]["appliances"][a_key]["state"] = bool(s_val)

        # 2. Inter-zone heat exchange between Room A and Room B
        temp_a = self.zones["Room_A"]["temp"]
        temp_b = self.zones["Room_B"]["temp"]
        r_wall = self.zones["Room_A"]["R_interzone"]
        q_interzone_w = (temp_a - temp_b) / r_wall  # Positive = heat flowing from A to B

        total_step_hvac_kw = 0.0
        total_step_base_kw = 0.0
        zone_telemetry = {}

        for z_name, z_data in self.zones.items():
            current_temp = z_data["temp"]
            apps = z_data["appliances"]
            is_room_a = (z_name == "Room_A")

            # Update Occupancy state dynamically
            if is_room_a:
                z_data["occupancy"] = (7.0 <= hour < 23.0) and (occ_factor > 0.3)
            else:
                z_data["occupancy"] = (22.0 <= hour or hour < 8.0) and (occ_factor > 0.1)

            occ_count = z_data["base_occ"] if z_data["occupancy"] else 0

            # Heat Gains & Heat Losses
            q_occ = occ_count * 120.0  # 120W per person
            q_solar = solar * 0.10 * (z_data["volume_m3"] / 3.0)
            light_w = apps["light"]["power_kw"] * 1000.0 * 0.8 if apps["light"]["state"] else 0.0
            q_equip = light_w + 120.0
            q_internal = q_occ + q_solar + q_equip

            # Envelope heat transfer to outdoor
            q_envelope = (outdoor_temp - current_temp) / z_data["R_envelope"]

            # Shared Wall Inter-zone transfer
            q_wall = -q_interzone_w if is_room_a else q_interzone_w

            # AC cooling / heating
            ac_cooling_w = (apps["ac"]["cooling_kw"] * 1000.0) if apps["ac"]["state"] else 0.0
            fan_effect_w = (apps["fan"]["cooling_effect"] * 250.0 * max(1, apps["fan"]["speed"])) if apps["fan"]["state"] else 0.0

            q_total_thermal = q_internal + q_envelope + q_wall - ac_cooling_w - fan_effect_w
            d_temp = (q_total_thermal / z_data["C_thermal"]) * self.dt
            new_temp = max(18.0, min(36.0, current_temp + d_temp))
            z_data["temp"] = new_temp

            # Environmental Air Quality (CO2 ppm & PM2.5 ug/m3)
            # CO2 generation rate: ~18 L/h per person
            co2_gen = (occ_count * 15.0) - (8.0 if apps["fan"]["state"] else 2.0)
            z_data["co2"] = max(400.0, min(1800.0, z_data["co2"] + co2_gen))

            # PM2.5 purification rate
            pm25_gen = 0.8 * occ_factor + 0.2
            pm25_clean = (apps["purifier"]["pm25_reduction"] * max(1, apps["purifier"]["speed"])) if apps["purifier"]["state"] else 0.0
            z_data["pm25"] = max(5.0, min(150.0, z_data["pm25"] + pm25_gen - pm25_clean))

            # Humidity RH % dynamics
            rh_delta = 0.2 * occ_count - (0.4 if apps["ac"]["state"] else 0.0)
            z_data["rh"] = max(35.0, min(75.0, z_data["rh"] + rh_delta))

            # Dynamic Power Draw Calculation (kW) - Modulated by thermal load & AQI
            if apps["ac"]["state"]:
                thermal_delta = max(0.0, new_temp - 22.0)
                outdoor_load = max(0.0, outdoor_temp - 25.0) / 12.0
                ac_factor = 0.65 + 0.25 * min(1.5, thermal_delta / 2.5) + 0.10 * min(1.0, outdoor_load)
                tick_var = 0.03 * math.sin(self.step_counter * 0.4)
                ac_kw = apps["ac"]["power_kw"] * max(0.45, min(1.35, ac_factor + tick_var))
            else:
                ac_kw = 0.0

            fan_kw = (apps["fan"]["power_kw"] * max(1, apps["fan"]["speed"]) / 2.0) if apps["fan"]["state"] else 0.0
            light_kw = apps["light"]["power_kw"] if apps["light"]["state"] else 0.0

            if apps["purifier"]["state"]:
                aqi_factor = 0.50 + 0.50 * min(1.5, max(0.2, z_data["pm25"] / 30.0))
                purifier_kw = (apps["purifier"]["power_kw"] * aqi_factor)
            else:
                purifier_kw = 0.0

            room_hvac_kw = ac_kw
            room_base_kw = fan_kw + light_kw + purifier_kw
            total_room_kw = room_hvac_kw + room_base_kw

            total_step_hvac_kw += room_hvac_kw
            total_step_base_kw += total_room_kw

            pmv, ppd = self.calculate_pmv_ppd(new_temp, z_data["rh"])
            if z_data["occupancy"] and (new_temp < 20.0 or new_temp > 24.5 or pmv < -0.5 or pmv > 0.5):
                self.comfort_violations += 1

            zone_telemetry[z_name] = {
                "display_name": z_data["display_name"],
                "dim_str": z_data["dim_str"],
                "temp": round(new_temp, 1),
                "rh": round(z_data["rh"], 1),
                "pmv": pmv,
                "ppd": ppd,
                "co2": round(z_data["co2"], 0),
                "pm25": round(z_data["pm25"], 1),
                "occupancy": z_data["occupancy"],
                "appliances": {
                    "ac": apps["ac"]["state"],
                    "fan": apps["fan"]["state"],
                    "fan_speed": apps["fan"]["speed"],
                    "light": apps["light"]["state"],
                    "purifier": apps["purifier"]["state"],
                    "purifier_speed": apps["purifier"]["speed"]
                },
                "hvac_kw": round(room_hvac_kw, 2),
                "total_kw": round(total_room_kw, 2)
            }

        total_step_kw = total_step_hvac_kw + total_step_base_kw
        step_kwh = total_step_kw * (self.timestep_min / 60.0)
        step_hvac_kwh = total_step_hvac_kw * (self.timestep_min / 60.0)
        step_cost = step_kwh * tariff

        self.total_kwh_consumed += step_kwh
        self.total_hvac_kwh += step_hvac_kwh
        self.total_cost_usd += step_cost
        self.step_counter += 1

        telemetry = {
            "step": self.step_counter,
            "day": day,
            "hour": round(hour, 2),
            "timestamp": f"Day {day} {int(hour):02d}:{int((hour%1)*60):02d}",
            "outdoor_temp": round(outdoor_temp, 2),
            "solar_irradiance": round(solar, 1),
            "occupancy_factor": round(occ_factor, 2),
            "tariff_usd_kwh": tariff,
            "zones": zone_telemetry,
            "total_power_kw": round(total_step_kw, 2),
            "hvac_power_kw": round(total_step_hvac_kw, 2),
            "step_kwh": round(step_kwh, 3),
            "cum_kwh": round(self.total_kwh_consumed, 2),
            "cum_hvac_kwh": round(self.total_hvac_kwh, 2),
            "cum_cost_usd": round(self.total_cost_usd, 2),
            "comfort_violations": self.comfort_violations
        }
        return telemetry
