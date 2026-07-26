"""
MCP and Building Appliance Tool Specifications for the Open-Source LLM Physical AI Agent.
Fully compatible with Honeywell BMS API schemas, Model Context Protocol (MCP), and OpenAI/Gemini/Qwen tool calls.
"""

BUILDING_TOOLS_SCHEMA = [
    {
        "type": "function",
        "function": {
            "name": "setACTemperature",
            "description": "Sets the target cooling temperature setpoint for a specific room AC.",
            "parameters": {
                "type": "object",
                "properties": {
                    "room": {"type": "string", "enum": ["Room_A", "Room_B"]},
                    "setpoint": {"type": "number", "minimum": 18.0, "maximum": 28.0}
                },
                "required": ["room", "setpoint"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "turnACOn",
            "description": "Turns ON the AC unit in a room.",
            "parameters": {
                "type": "object",
                "properties": {"room": {"type": "string", "enum": ["Room_A", "Room_B"]}},
                "required": ["room"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "turnACOff",
            "description": "Turns OFF the AC unit in a room to save energy.",
            "parameters": {
                "type": "object",
                "properties": {"room": {"type": "string", "enum": ["Room_A", "Room_B"]}},
                "required": ["room"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "setFanSpeed",
            "description": "Adjusts ceiling fan speed (1=Low, 2=Medium, 3=High) to distribute cool air efficiently.",
            "parameters": {
                "type": "object",
                "properties": {
                    "room": {"type": "string", "enum": ["Room_A", "Room_B"]},
                    "speed": {"type": "integer", "minimum": 0, "maximum": 3}
                },
                "required": ["room", "speed"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "turnFanOn",
            "description": "Turns ON the ceiling fan in a room.",
            "parameters": {
                "type": "object",
                "properties": {"room": {"type": "string", "enum": ["Room_A", "Room_B"]}},
                "required": ["room"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "turnFanOff",
            "description": "Turns OFF the ceiling fan in a room.",
            "parameters": {
                "type": "object",
                "properties": {"room": {"type": "string", "enum": ["Room_A", "Room_B"]}},
                "required": ["room"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "turnLightOn",
            "description": "Turns ON room lighting.",
            "parameters": {
                "type": "object",
                "properties": {"room": {"type": "string", "enum": ["Room_A", "Room_B"]}},
                "required": ["room"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "turnLightOff",
            "description": "Turns OFF room lighting when unoccupied.",
            "parameters": {
                "type": "object",
                "properties": {"room": {"type": "string", "enum": ["Room_A", "Room_B"]}},
                "required": ["room"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "turnPurifierOn",
            "description": "Activates Air Purifier when PM2.5 or CO2 levels exceed healthy thresholds.",
            "parameters": {
                "type": "object",
                "properties": {"room": {"type": "string", "enum": ["Room_A", "Room_B"]}},
                "required": ["room"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "turnPurifierOff",
            "description": "Deactivates Air Purifier when air quality returns to healthy levels.",
            "parameters": {
                "type": "object",
                "properties": {"room": {"type": "string", "enum": ["Room_A", "Room_B"]}},
                "required": ["room"]
            }
        }
    }
]


class ToolExecutor:
    """Handles parsing and execution of MCP tool calls returned by the Open-Source LLM agent."""

    @staticmethod
    def execute_tool(tool_name: str, arguments: dict) -> dict:
        room = arguments.get("room", "Room_A")
        val = arguments.get("setpoint") or arguments.get("speed") or True

        return {
            "status": "success",
            "action": f"{tool_name}({room}, {val})",
            "value": val,
            "control_payload": {
                "mcp_tool_call": {
                    "room": room,
                    "tool_name": tool_name,
                    "value": val
                }
            },
            "message": f"Executed MCP Tool {tool_name} on {room} with value={val}"
        }
