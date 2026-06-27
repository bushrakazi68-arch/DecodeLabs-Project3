"""
DecodeLabs - Industrial Training Kit
Project 3: Enterprise Random Password Generator (Web Interface Edition)

This script starts a local development server. 
Run the script, then open http://localhost:8080 in any web browser.
"""

import http.server
import math
import secrets
import string
import urllib.parse


def calculate_entropy(length: int, pool_size: int) -> float:
    """Calculates information entropy: E = L * log2(R)"""
    if pool_size <= 0 or length <= 0:
        return 0.0
    return length * math.log2(pool_size)


def generate_enterprise_password(length: int) -> tuple[str, float, int]:
    """Core process engine: O(N) complexity using cryptographically secure secrets."""
    character_pool = string.ascii_letters + string.digits + string.punctuation
    pool_size = len(character_pool)
    
    # Secure O(N) accumulation using secrets.choice and .join()
    password_list = [secrets.choice(character_pool) for _ in range(length)]
    secure_password = "".join(password_list)
    
    entropy_bits = calculate_entropy(length, pool_size)
    return secure_password, entropy_bits, pool_size


# HTML UI Template mapped out to match the Input-Process-Output scaffold
HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>DecodeLabs - Password Engine</title>
    <style>
        body {{ font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; background-color: #0f172a; color: #e2e8f0; padding: 40px; display: flex; justify-content: center; }}
        .card {{ background-color: #1e293b; padding: 30px; border-radius: 12px; box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.3); max-width: 500px; width: 100%; border: 1px solid #334155; }}
        h2 {{ color: #38bdf8; margin-top: 0; text-align: center; border-bottom: 2px solid #334155; padding-bottom: 10px; }}
        label {{ display: block; margin: 20px 0 8px; font-weight: 600; color: #94a3b8; }}
        input[type="number"] {{ width: 100%; padding: 10px; border-radius: 6px; border: 1px solid #475569; background-color: #0f172a; color: #fff; box-sizing: border-box; font-size: 16px; }}
        button {{ width: 100%; background-color: #0284c7; color: white; padding: 12px; border: none; border-radius: 6px; font-size: 16px; font-weight: bold; cursor: pointer; margin-top: 20px; transition: background 0.2s; }}
        button:hover {{ background-color: #0369a1; }}
        .result-box {{ margin-top: 25px; padding: 15px; background-color: #0f172a; border-left: 4px solid #38bdf8; border-radius: 4px; }}
        .password {{ font-family: monospace; font-size: 18px; color: #34d399; word-break: break-all; select-all: text; }}
        .metrics {{ font-size: 13px; color: #94a3b8; margin-top: 10px; line-height: 1.6; }}
        .warning {{ color: #f43f5e; font-size: 13px; margin-top: 5px; }}
    </style>
</head>
<body>
    <div class="card">
        <h2>DecodeLabs Entropy Engine</h2>
        <form method="GET" action="/">
            <label for="length">Target Password Length (NIST Target &ge; 15):</label>
            <input type="number" id="length" name="length" min="1" max="128" value="{current_length}">
            <button type="submit">Generate Secure Provisions</button>
        </form>
        
        {result_placeholder}
    </div>
</body>
</html>
"""


class EnterpriseWebHandler(http.server.BaseHTTPRequestHandler):
    """System Interface Phase: Maps HTTP requests to backend operational modules."""
    
    def do_GET(self):
        # Parse the URL queries to capture Phase 1 inputs safely
        parsed_url = urllib.parse.urlparse(self.path)
        query_params = urllib.parse.parse_qs(parsed_url.query)
        
        current_length = 15  # Default engineering floor configuration
        result_html = ""
        
        if 'length' in query_params:
            try:
                # Phase 1 Input Extraction and Data Validation
                length_input = int(query_params['length'][0])
                if 1 <= length_input <= 128:
                    current_length = length_input
                    
                    # Phase 2 Processing Engine
                    password, entropy, pool_size = generate_enterprise_password(current_length)
                    
                    # Phase 3 Assessment Architecture
                    if entropy < 64:
                        strength = "WEAK (Vulnerable to modern parallel GPU arrays)"
                    elif entropy < 80:
                        strength = "MODERATE (Standard credential layout)"
                    else:
                        strength = "ENTERPRISE GRADE (Mathematically secure against multi-GPU clusters)"
                    
                    warning_msg = ""
                    if current_length < 15:
                        warning_msg = "<div class='warning'>⚠️ Warning: Below standard NIST length guidelines.</div>"
                    
                    # Formatting safe HTML provisions
                    result_html = f"""
                    <div class="result-box">
                        <label>Generated Asset:</label>
                        <div class="password">{password}</div>
                        {warning_msg}
                        <div class="metrics">
                            <strong>Entropy Density:</strong> {entropy:.2f} bits<br>
                            <strong>Pool Scale (R):</strong> {pool_size} assets<br>
                            <strong>Profile Classification:</strong> {strength}
                        </div>
                    </div>
                    """
            except ValueError:
                result_html = "<div class='result-box' style='border-left-color: #f43f5e;'>Invalid parameter values tracked.</div>"

        # Serve Phase 3 outputs completely to the external environment (Browser interface)
        self.send_response(200)
        self.send_header("Content-type", "text/html")
        self.end_headers()
        
        response_body = HTML_TEMPLATE.format(
            current_length=current_length,
            result_placeholder=result_html
        )
        self.wfile.write(response_body.encode('utf-8'))

    # Mute standard background console spam to maintain clear system execution records
    def log_message(self, format, *args):
        return


if __name__ == "__main__":
    PORT = 8080
    server = http.server.HTTPServer(('localhost', PORT), EnterpriseWebHandler)
    print("=" * 60)
    print(f" DECODELABS WEB INFRASTRUCTURE LIVE AT: http://localhost:{PORT} ")
    print(" [CONTROL] Press Ctrl+C in this terminal window to stop the server ")
    print("=" * 60)
    
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\n[SYSTEM] Server terminated gracefully.")
        server.server_close()