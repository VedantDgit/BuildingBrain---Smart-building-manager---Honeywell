import time
from typing import Dict, Any, Tuple


class LatencyAndSafetyManager:
    """
    Manages prompt latency, token optimization, prompt caching,
    and fast local safety guardrails to ensure deterministic real-time response.
    """

    def __init__(self, latency_budget_ms: float = 300.0):
        self.latency_budget_ms = latency_budget_ms
        self.last_state_hash = ""
        self.cached_decision = None
        self.cache_hits = 0
        self.cache_misses = 0

    def calculate_state_signature(self, telemetry: Dict[str, Any]) -> str:
        """
        Computes a coarse discrete signature of the building state to enable prompt caching.
        """
        hour_bin = int(telemetry.get("hour", 0))
        tariff = telemetry.get("tariff_usd_kwh", 0.12)
        avg_temp = round(sum(z["temp"] for z in telemetry.get("zones", {}).values()) / max(1, len(telemetry.get("zones", {}))), 1)
        occ = round(telemetry.get("occupancy_factor", 0.0), 1)
        return f"H:{hour_bin}_Tariff:{tariff}_Temp:{avg_temp}_Occ:{occ}"

    def check_cached_control(self, telemetry: Dict[str, Any]) -> Tuple[bool, Dict[str, Any]]:
        """
        Checks if building state is stable enough to use cached control response, avoiding redundant LLM round-trips.
        """
        sig = self.calculate_state_signature(telemetry)
        if sig == self.last_state_hash and self.cached_decision is not None:
            self.cache_hits += 1
            return True, self.cached_decision
        
        self.last_state_hash = sig
        self.cache_misses += 1
        return False, {}

    def update_cache(self, decision: Dict[str, Any]):
        """Caches the latest valid LLM control decision."""
        self.cached_decision = decision

    def enforce_safety_guardrails(self, telemetry: Dict[str, Any], proposed_action: Dict[str, Any]) -> Dict[str, Any]:
        """
        Deterministic safety guardrail wrapper.
        Enforces ASHRAE 55 thermal comfort boundaries (Zone Temp 20.0C to 24.5C)
        regardless of LLM prompt output or network delays.
        """
        action = dict(proposed_action) if proposed_action else {}
        
        # Extract zone temperatures
        zones = telemetry.get("zones", {})
        z1_temp = zones.get("Zone_1_Executive", {}).get("temp", 22.0)
        z2_temp = zones.get("Zone_2_OpenOffice", {}).get("temp", 22.0)
        max_zone_temp = max(z1_temp, z2_temp)
        min_zone_temp = min(z1_temp, z2_temp)

        cool_sp = action.get("cool_setpoint", 23.5)
        
        # Guardrail 1: High temp safety clamp
        if max_zone_temp > 23.6:
            # Override cooling setpoint to prevent thermal comfort violation
            cool_sp = min(cool_sp, 23.0)
            action["cool_setpoint"] = cool_sp
            action["guardrail_triggered"] = True
            action["guardrail_reason"] = f"Safety override: Zone temperature ({max_zone_temp:.1f}°C) approaching comfort limit 24.5°C."

        # Guardrail 2: Low temp safety clamp
        if min_zone_temp < 20.2:
            heat_sp = max(action.get("heat_setpoint", 20.5), 21.0)
            action["heat_setpoint"] = heat_sp
            action["guardrail_triggered"] = True

        # Guardrail 3: Server Room Protection
        srv_temp = zones.get("Zone_3_ServerRoom", {}).get("temp", 20.5)
        if srv_temp > 22.0:
            action["server_cooling_boost"] = True

        return action
