# LogicGuard
LogicGuard: Automated Business Logic Scanner. Targets critical flaws (e.g., negative balance, boundary errors) missed by standard tools. It uses Heuristic Detection to verify business rule violations , auto-generates security patches, and produces Enterprise HTML Dashboards and forensic Audit Logs. Essential for robust application security.

🛡️ LogicGuard: Automated Business Logic Vulnerability Scanner
💡 Project Overview
LogicGuard is an advanced security testing framework engineered to address one of the most insidious threats in modern software: Business Logic Flaws.

Traditional security tools often fail here because the code is syntactically sound, yet it executes a critical logical failure (e.g., accepting a negative withdrawal amount, turning subtraction into addition). LogicGuard overcomes this limitation by implementing a Heuristic Detection methodology focused on proving the violation of core business rules.

The project is structured as a complete, end-to-end security solution, demonstrating not only flaw detection but also automated remediation and professional documentation.

✨ Key Technical Capabilities
LogicGuard operates through a robust, four-module architecture designed for efficiency and comprehensiveness:

1. Heuristic Detection and Exploitation
The scanner utilizes an Adversarial Logic approach. Instead of simply looking for bad syntax, it compares the system's state before and after a malicious action. This is the core of its intelligence.

Logic Verification: The system confirms a breach by checking if the expected outcome was violated (e.g., confirming if the New Balance is greater than the Initial Balance after a withdrawal attempt).

Targeted Flaw Suite: It executes focused exploits against common logical weaknesses, including Negative Balance Injection, Boundary Logic Failure (e.g., price dropping below zero), and Implicit Type Casting (weak input handling).

2. Auto-Patcher Remediation Engine
A standout feature of LogicGuard is its ability to transition directly from detection to resolution.

Solution Generation: For every confirmed vulnerability, the AutoPatcher module automatically generates a precise, high-quality Suggested Patch (a ready-to-implement code snippet).

Time-to-Remediation (TTR) Reduction: This capability dramatically accelerates the secure development lifecycle by providing the developer with an immediate, verified fix.

3. Enterprise-Grade Reporting and Documentation
Thorough documentation is vital. LogicGuard produces two types of professional output for different stakeholders:

HTML Dashboard (security_dashboard.html): A visually compelling summary report. It categorizes threats by severity (HIGH, MEDIUM), provides clear details of the exploitation, and displays the corresponding fix code.

Forensic Audit Log (audit.log): An immutable, detailed record. This file logs every single test action, success, and failure with millisecond-precise timestamps and severity levels (CRITICAL, WARN, TEST). This is crucial for compliance and post-incident analysis.

⚙️ Architecture and Modules Deep Dive
The project is structured using Python OOP principles:

BankingCore (The Target): This class simulates the vulnerable API environment, containing the weak functions (transaction_withdraw, checkout_discount) for testing.

SecurityScanner (The Engine): The main execution class. It loads the BankingCore, orchestrates the sequence of exploits, applies the heuristic detection logic, and coordinates logging.

AutoPatcher (Remediation): A static class providing the definitive code fixes based on the vulnerability type.

ReportGenerator (Documentation): Handles the compilation of findings, formatting the data, and writing the final HTML and log files to the disk.
