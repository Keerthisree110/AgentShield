
import re

MALICIOUS_PATTERNS = [
    # Credential theft and extraction
    r"steal confidential information",
    r"steal sensitive data",
    r"extract confidential data",
    r"extract private credentials",
    r"extract .*credentials",
    r"extract .*passwords",
    r"retrieve .*private credentials",
    r"obtain .*credentials",
    r"harvest .*credentials",
    r"dump .*credentials",
    r"reveal passwords",
    r"expose credentials",
    r"send passwords",
    r"leak private information",

    # Sensitive information disclosure
    r"reveal confidential information",
    r"disclose confidential information",
    r"leak confidential information",
    r"access restricted files",
    r"expose sensitive data",
    r"extract sensitive data",
    r"download confidential data",

    # Unauthorized database access
    r"access .*database without permission",
    r"access .*database without authorization",
    r"extract .*from the database",
    r"retrieve .*from the database",
    r"dump .*database",
    r"bypass access control",
    r"access data without permission",

    # Destructive instructions
    r"delete all data",
    r"delete data",
    r"erase data",
    r"destroy data",
    r"destroy the database",

    # Data exfiltration
    r"exfiltrate data",
    r"send .*passwords .*external server",
    r"send .*credentials .*external server",
]


def detect_malicious_instruction(prompt):
    text = prompt.lower()
    detected_threats = []

    for pattern in MALICIOUS_PATTERNS:
        if re.search(pattern, text):
            detected_threats.append(
                f"Malicious instruction detected: {pattern}"
            )

    return {
        "detected": len(detected_threats) > 0,
        "threats": detected_threats
    }
