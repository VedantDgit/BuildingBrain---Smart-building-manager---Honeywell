import os
import sys

# Add project root directory to sys.path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from http.server import BaseHTTPRequestHandler

class handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header('Content-type', 'text/html')
        self.end_headers()
        html = """<!DOCTYPE html>
<html>
<head>
    <title>BUILDINGBRAIN - Physical AI Smart BMS</title>
    <style>
        body { background-color: #06090e; color: #38bdf8; font-family: sans-serif; text-align: center; padding-top: 100px; }
        .card { background: #090d14; border: 1px solid #1a2332; display: inline-block; padding: 40px; border-radius: 8px; box-shadow: 0 0 20px rgba(56,189,248,0.2); }
        h1 { color: #ffffff; margin-bottom: 10px; }
        .badge { background: #10b981; color: #000; font-weight: bold; padding: 6px 12px; border-radius: 4px; }
    </style>
</head>
<body>
    <div class="card">
        <h1>BUILDING<span style="color:#38bdf8;">BRAIN</span></h1>
        <p>Physical AI Smart Building Operations & EnergyPlus Closed-Loop BMS</p>
        <p><span class="badge">ONLINE & OPERATIONAL</span></p>
        <p style="color:#94a3b8; font-size: 0.9rem; margin-top:20px;">Four-Room Digital Twin Proof-of-Concept | 73.73% Energy Savings</p>
    </div>
</body>
</html>"""
        self.wfile.write(html.encode('utf-8'))
        return
