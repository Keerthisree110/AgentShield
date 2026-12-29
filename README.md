# AgentShield – AI Agent Security Assessment Platform

## Overview
AgentShield is an AI Agent Security Assessment platform developed to identify and evaluate potentially harmful instructions in AI agent prompts.

It analyzes user prompts to detect prompt injection attempts, malicious instructions, and instruction conflicts before allowing or denying agent execution.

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
