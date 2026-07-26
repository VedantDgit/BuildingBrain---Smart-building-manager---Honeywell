from typing import List, Dict, Any


class SimulationLogCompressor:
    """
    Handles context window optimization for lengthy EnergyPlus simulation logs.
    Implements sliding window summaries, event-driven delta compression, and token-reduced structured formats.
    """

    def __init__(self, window_size: int = 12):
        self.window_size = window_size  # 12 steps = 2 hours of 10-min ticks
        self.raw_history: List[Dict[str, Any]] = []
        self.compressed_summaries: List[Dict[str, Any]] = []

    def append_step_log(self, telemetry: Dict[str, Any], action: Dict[str, Any]):
        """Appends a new simulation step log and periodically compresses context."""
        entry = {
            "step": telemetry.get("step"),
            "timestamp": telemetry.get("timestamp"),
            "hour": telemetry.get("hour"),
            "tariff": telemetry.get("tariff_usd_kwh"),
            "outdoor_temp": telemetry.get("outdoor_temp"),
            "hvac_kw": float(telemetry.get("hvac_power_kw") or 0.0),
            "action": action.get("action", "idle"),
            "guardrail": action.get("guardrail_triggered", False)
        }
        self.raw_history.append(entry)

        # Trigger sliding window rollup every `window_size` steps
        if len(self.raw_history) % self.window_size == 0:
            self._compress_window()

    def _compress_window(self):
        """Compresses the latest window into a compact statistical summary block."""
        recent = self.raw_history[-self.window_size:]
        hvac_vals = [float(r.get("hvac_kw") or 0.0) for r in recent]
        avg_hvac_kw = sum(hvac_vals) / len(hvac_vals) if hvac_vals else 0.0
        peak_hvac_kw = max(hvac_vals) if hvac_vals else 0.0
        actions_taken = [r["action"] for r in recent if r["action"] != "idle"]
        
        summary = {
            "step_range": f"{recent[0]['step']}-{recent[-1]['step']}",
            "time_window": f"{recent[0]['timestamp']} -> {recent[-1]['timestamp']}",
            "avg_hvac_kw": round(avg_hvac_kw, 2),
            "peak_hvac_kw": round(peak_hvac_kw, 2),
            "actions_executed": actions_taken,
            "token_reduction_ratio": f"{self.window_size}:1"
        }
        self.compressed_summaries.append(summary)

    def get_llm_context_summary(self) -> str:
        """
        Formats compressed history into a token-optimized markdown block suitable for LLM system context.
        """
        if not self.compressed_summaries:
            return "No historical summary available yet."

        lines = ["### Compressed Simulation History (Sliding Window Summaries)"]
        for s in self.compressed_summaries[-5:]: # Keep last 5 window summaries (10 hours)
            lines.append(f"- **Window {s['step_range']} ({s['time_window']})**: Avg HVAC: {s['avg_hvac_kw']} kW | Peak: {s['peak_hvac_kw']} kW | Actions: {s['actions_executed']}")
        return "\n".join(lines)
