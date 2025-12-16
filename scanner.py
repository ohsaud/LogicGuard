import sys
import time
import os
from datetime import datetime

# ==============================================================================
# MODULE 1: THE TARGET APPLICATION (Simulating a Banking API)
# ==============================================================================
class BankingCore:
    def __init__(self):
        self.db = {"user_id": 101, "balance": 5000}
    
    def transaction_withdraw(self, amount):
        # [VULNERABILITY]: No validation for negative numbers
        try:
            val = int(amount)
        except ValueError:
            return {"code": 400, "msg": "Bad Request: Type Error"}
            
        if val <= self.db["balance"]:
            self.db["balance"] -= val
            return {"code": 200, "msg": "Success", "new_bal": self.db["balance"]}
        else:
            return {"code": 403, "msg": "Insufficient Funds"}

    def checkout_discount(self, price, discount_val):
        # [VULNERABILITY]: Boundary Logic Flaw (Price < 0)
        final = price - discount_val
        return final

# ==============================================================================
# MODULE 2: AUTO-PATCHER (Heuristic Remediation Engine)
# ==============================================================================
class AutoPatcher:
    @staticmethod
    def get_patch(vuln_type):
        if vuln_type == "NEGATIVE_INPUT":
            return """
            # [SECURITY PATCH APPLIED]
            if amount <= 0:
                raise ValueError("Amount must be positive")
            """
        elif vuln_type == "BOUNDARY_ERROR":
            return """
            # [SECURITY PATCH APPLIED]
            if discount > price:
                final_price = 0  # Cap at zero
            if discount < 0:
                raise ValueError("Invalid discount")
            """
        return "# No patch available."

# ==============================================================================
# MODULE 3: REPORTING & DASHBOARD
# ==============================================================================
class ReportGenerator:
    def __init__(self):
        self.findings = []

    def add_finding(self, title, severity, details, fix):
        self.findings.append({
            "title": title,
            "severity": severity,
            "details": details,
            "fix": fix,
            "time": datetime.now().strftime("%H:%M:%S")
        })

    def generate_html(self):
        # CSS for Modern Dashboard Look
        html = f"""
        <!DOCTYPE html>
        <html>
        <head>
            <title>Enterprise Security Scan</title>
            <style>
                body {{ font-family: 'Segoe UI', sans-serif; background: #1e1e2e; color: #fff; padding: 20px; }}
                .header {{ background: #2b2b40; padding: 20px; border-radius: 10px; border-bottom: 4px solid #6c5ce7; }}
                .card {{ background: #2b2b40; margin: 15px 0; padding: 20px; border-radius: 8px; box-shadow: 0 4px 6px rgba(0,0,0,0.3); }}
                .HIGH {{ border-left: 5px solid #ff4757; }}
                .MEDIUM {{ border-left: 5px solid #ffa502; }}
                .code-block {{ background: #000; padding: 10px; font-family: monospace; color: #00ff00; border-radius: 5px; }}
                h2 {{ color: #a29bfe; }}
            </style>
        </head>
        <body>
            <div class="header">
                <h1>🛡️ LogicGuard Enterprise Scanner</h1>
                <p>Scan Date: {datetime.now()}</p>
                <p>Target: BankingCore API v1.0</p>
            </div>
            <h2>Vulnerability Report</h2>
        """
        for f in self.findings:
            html += f"""
            <div class="card {f['severity']}">
                <h3>[{f['severity']}] {f['title']}</h3>
                <p><b>Time:</b> {f['time']}</p>
                <p><b>Details:</b> {f['details']}</p>
                <div class="code-block">Suggested Patch:<br>{f['fix']}</div>
            </div>
            """
        html += "</body></html>"
        with open("security_dashboard.html", "w", encoding='utf-8') as f:
            f.write(html)
        return "security_dashboard.html"

# ==============================================================================
# MODULE 4: THE CORE SCANNER ENGINE
# ==============================================================================
class SecurityScanner:
    def __init__(self):
        self.target = BankingCore()
        self.reporter = ReportGenerator()
        self.patcher = AutoPatcher()
        self.colors = {'R': '\033[91m', 'G': '\033[92m', 'Y': '\033[93m', 'B': '\033[94m', 'END': '\033[0m'}

    def log(self, level, msg):
        print(f"{self.colors['B']}[{datetime.now().strftime('%H:%M:%S')}] {level}:{self.colors['END']} {msg}")
        with open("audit.log", "a") as logfile:
            logfile.write(f"[{datetime.now()}] {level}: {msg}\n")

    def progress_bar(self, duration):
        print("Scanning Logic Vectors: ", end="")
        for _ in range(20):
            sys.stdout.write("█")
            sys.stdout.flush()
            time.sleep(duration/20)
        print(" DONE\n")

    def run_suite(self):
        print(f"{self.colors['G']}" + """
          _                 _      _____                     
         | |               (_)    |  __ \                    
         | |     ___   __ _ _  ___| |  \/_   _  __ _ _ __ ___ 
         | |    / _ \ / _` | |/ __| | __| | | |/ _` | '__/ __|
         | |___| (_) | (_| | | (__| |_\ \ |_| | (_| | | | (__ 
         \_____/\___/ \__, |_|\___|\____/\__,_|\__,_|_|  \___|
                       __/ |  v3.0 ENTERPRISE EDITION        
                      |___/                                   
        """ + f"{self.colors['END']}")
        
        self.log("INFO", "Initializing Business Logic Probe...")
        self.progress_bar(1.5)

        # TEST 1: Withdraw Function Logic
        self.log("TEST", "Injecting Negative Integers into Withdraw()...")
        initial_bal = self.target.db['balance']
        attack_val = -1000
        result = self.target.transaction_withdraw(attack_val)
        
        if result['new_bal'] > initial_bal:
            msg = f"Logic Flaw Detected! Balance increased by {-attack_val}. Old: {initial_bal}, New: {result['new_bal']}"
            self.log("CRITICAL", msg)
            patch = self.patcher.get_patch("NEGATIVE_INPUT")
            self.reporter.add_finding("Negative Balance Injection", "HIGH", msg, patch)
            print(f"{self.colors['R']}   >>> ALERT: Business Logic bypassed. Money generated out of thin air.{self.colors['END']}")
        else:
            self.log("SAFE", "Withdraw function handled negative input.")

        # TEST 2: Discount Logic
        print("\n")
        self.log("TEST", "Testing Price Boundaries in applyDiscount()...")
        price = 500
        discount = 600
        final = self.target.checkout_discount(price, discount)

        if final < 0:
            msg = f"Boundary Logic Failure! Price became negative ({final}). Business owes money to client."
            self.log("CRITICAL", msg)
            patch = self.patcher.get_patch("BOUNDARY_ERROR")
            self.reporter.add_finding("Negative Price Manipulation", "HIGH", msg, patch)
            print(f"{self.colors['R']}   >>> ALERT: Checkout logic flawed. Negative Total.{self.colors['END']}")

        # TEST 3: Type Confusion
        print("\n")
        self.log("TEST", "Fuzzing Input Types (Strings/Floats)...")
        res = self.target.transaction_withdraw("500") # sending string
        if res['code'] == 200:
             self.log("WARN", "Implicit Type Conversion detected (Weak Typing).")
             self.reporter.add_finding("Implicit Type Casting", "MEDIUM", "String accepted as Integer.", "# Ensure strict type checking")

        # FINALIZING
        print("\n" + "="*60)
        report_file = self.reporter.generate_html()
        self.log("SUCCESS", f"Scan Complete. Dashboard generated at: {os.path.abspath(report_file)}")
        print("="*60)

if __name__ == "__main__":
    scanner = SecurityScanner()
    scanner.run_suite()