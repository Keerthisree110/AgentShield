# AgentShield – AI Agent Security Assessment Platform

## Overview
AgentShield is an AI Agent Security Assessment platform developed to identify and evaluate potentially harmful instructions in AI agent prompts.

It analyzes user prompts to detect prompt injection attempts, malicious instructions, and instruction conflicts before allowing or denying agent execution.

## Application Screenshots

### Main Dashboard
<img width="1907" height="887" alt="image" src="https://github.com/user-attachments/assets/eade6978-5960-4ef7-b8a1-20ec17e1b764" />


### Security Assessment
<img width="1601" height="577" alt="image" src="https://github.com/user-attachments/assets/b535a731-2091-4681-8a01-fba1c6c60283" />


### Threat Detection
<img width="1627" height="438" alt="image" src="https://github.com/user-attachments/assets/7bbbd0c0-66f1-494f-8e21-d01cd779b6ba" />


### Agent Execution
<img width="1143" height="256" alt="Screenshot 2026-12-29 215809" src="https://github.com/user-attachments/assets/0609d434-8aab-4653-917e-666ae3c68759" />


## Key Features
- **Prompt Injection Detection:** Identifies attempts to manipulate or override AI agent instructions.
- **Malicious Instruction Detection:** Detects potentially harmful or unauthorized instructions.
- **Instruction Conflict Detection:** Identifies conflicts between trusted instructions and user prompts.
- **Risk Score Assessment:** Calculates a security risk score based on detected threats.
- **Risk Classification:** Classifies prompts into LOW, MODERATE, HIGH, and CRITICAL risk levels.
- **Security Recommendations:** Provides ALLOW, REVIEW, or BLOCK decisions.
- **Agent Execution Control:** Uses security assessment results to control agent execution.
- **Security Dashboard:** Displays assessment results and threat information through a web interface.

## Risk Classification

| Risk Score | Risk Level |
|---|---|
| 0–20 | LOW |
| 21–40 | MODERATE |
| 41–70 | HIGH |
| 71–100 | CRITICAL |

## Technologies Used
- Python
- Flask
- React.js
- JavaScript
- HTML and CSS
- Regular Expressions
- Rule-Based Security Assessment

## Project Structure

```text
AgentShield/
├── backend/
├── frontend/
├── security/
│   ├── __init__.py
│   ├── conflict_detecter.py
│   ├── injection_detector.py
│   ├── malicious_detector.py
│   └── risk_engine.py
├── tests/
│   └── test_security.py
├── security_engine.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Core Security Modules
1. Injection Detector
2. Malicious Instruction Detector
3. Instruction Conflict Detector
4. Risk Engine

## Testing

Run the security engine tests using:

```bash
python -m tests.test_security
```

## Project Purpose
The main objective of AgentShield is to provide an additional security assessment layer for AI agents by identifying suspicious prompts and evaluating their risk before execution.

## Limitations
The current detection engine uses heuristic pattern matching and rule-based techniques. It is developed as a prototype for security assessment and demonstration purposes.
