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
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no">
    <title>BUILDINGBRAIN - Physical AI Smart BMS</title>
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Fira+Code:wght@400;600&family=Inter:wght@400;600;700;800&display=swap" rel="stylesheet">
    <style>
        * { box-sizing: border-box; margin: 0; padding: 0; }
        body {
            background-color: #06090e;
            color: #e2e8f0;
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
            display: flex;
            justify-content: center;
            align-items: center;
            min-height: 100vh;
            padding: 20px;
        }
        .container {
            width: 100%;
            max-width: 960px;
            background: #090d14;
            border: 1px solid #1a2332;
            border-radius: 12px;
            padding: 36px 28px;
            box-shadow: 0 0 30px rgba(56, 189, 248, 0.15);
            text-align: center;
        }
        .header {
            margin-bottom: 24px;
        }
        h1 {
            font-size: clamp(1.8rem, 5vw, 2.8rem);
            font-weight: 800;
            color: #ffffff;
            letter-spacing: -0.5px;
        }
        .brand-accent { color: #38bdf8; }
        .subtitle {
            font-size: clamp(0.9rem, 2.5vw, 1.15rem);
            color: #94a3b8;
            margin-top: 8px;
        }
        .badge {
            display: inline-block;
            background: rgba(16, 185, 129, 0.15);
            color: #10b981;
            border: 1px solid rgba(16, 185, 129, 0.4);
            font-family: 'Fira Code', monospace;
            font-weight: 600;
            font-size: 0.8rem;
            padding: 6px 14px;
            border-radius: 20px;
            margin-top: 14px;
        }
        
        /* Responsive Grid for Laptop, Tablet, Mobile */
        .metrics-grid {
            display: grid;
            grid-template-columns: repeat(4, 1fr);
            gap: 14px;
            margin: 30px 0;
        }
        .metric-card {
            background: #0d1522;
            border: 1px solid #1e293b;
            border-radius: 8px;
            padding: 16px 12px;
            text-align: center;
        }
        .metric-val {
            font-family: 'Fira Code', monospace;
            font-size: clamp(1.1rem, 3vw, 1.5rem);
            font-weight: 700;
            color: #38bdf8;
            margin-bottom: 4px;
        }
        .metric-label {
            font-size: 0.78rem;
            color: #94a3b8;
            text-transform: uppercase;
            letter-spacing: 0.5px;
        }

        /* Responsive Breakpoints */
        /* Tablet Breakpoint (768px and below) */
        @media screen and (max-width: 868px) {
            .metrics-grid {
                grid-template-columns: repeat(2, 1fr);
            }
            .container {
                padding: 24px 18px;
            }
        }
        /* Mobile Breakpoint (480px and below) */
        @media screen and (max-width: 480px) {
            .metrics-grid {
                grid-template-columns: 1fr;
            }
            .container {
                padding: 20px 14px;
            }
        }

        .footer-note {
            font-size: 0.82rem;
            color: #64748b;
            margin-top: 20px;
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>BUILDING<span class="brand-accent">BRAIN</span></h1>
            <p class="subtitle">Autonomous Physical AI Smart Building Operations & EnergyPlus Closed-Loop BMS</p>
            <span class="badge">ONLINE & OPERATIONAL</span>
        </div>

        <div class="metrics-grid">
            <div class="metric-card">
                <div class="metric-val">73.73%</div>
                <div class="metric-label">Energy Reduction</div>
            </div>
            <div class="metric-card">
                <div class="metric-val">70.78%</div>
                <div class="metric-label">Cost Savings</div>
            </div>
            <div class="metric-card">
                <div class="metric-val">40.46%</div>
                <div class="metric-label">Peak Demand Shaved</div>
            </div>
            <div class="metric-card">
                <div class="metric-val">0.03 ms</div>
                <div class="metric-label">Decision Latency</div>
            </div>
        </div>

        <p class="footer-note">Honeywell Smart Building Physical AI Hackathon | Multi-Zone Digital Twin Co-Simulation</p>
    </div>
</body>
</html>"""
        self.wfile.write(html.encode('utf-8'))
        return

