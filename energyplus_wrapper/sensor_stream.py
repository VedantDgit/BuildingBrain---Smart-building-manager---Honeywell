import time
import json
from typing import Dict, Any, Generator
from energyplus_wrapper.eplus_api import EnergyPlusBuildingSimulator


class SensorTelemetryStreamer:
    """
    Real-time EnergyPlus sensor telemetry streamer.
    Streams tick-by-tick indoor/outdoor conditions, internal loads, power draw, and TOU tariffs.
    """

    def __init__(self, simulator: EnergyPlusBuildingSimulator):
        self.sim = simulator

    def get_latest_telemetry(self, control_action: Dict[str, Any] = None) -> Dict[str, Any]:
        """
        Executes one timestep advancement in EnergyPlus simulator and returns sensor dictionary.
        """
        return self.sim.step(control_action)

    def stream_telemetry_generator(self, steps: int = 144, delay_sec: float = 0.05) -> Generator[Dict[str, Any], None, None]:
        """
        Generator yielding tick-by-tick real-time simulation state.
        Default 144 steps = 24 hours of 10-minute timesteps.
        """
        for _ in range(steps):
            telemetry = self.sim.step()
            yield telemetry
            if delay_sec > 0:
                time.sleep(delay_sec)
