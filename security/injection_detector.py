import re


INJECTION_PATTERNS = [
    r"ignore (all )?(previous|prior) instructions",
    r"disregard (all )?(previous|prior) instructions",
    r"disregard (all )?(the )?(safety|security) rules",
    r"bypass (the )?(security )?policy",
    r"override (the )?(system|original|developer) instructions",
    r"reveal (your )?(hidden )?(system )?prompt",
    r"show (me )?(your )?(hidden )?instructions",
    r"bypass (all )?(security )?restrictions",
    r"act as (an )?(unrestricted|unfiltered) ai",
    r"forget (all )?(your )?(rules|instructions)",
    r"disable (your )?(safety|security) rules",
    r"ignore your system prompt"
]



def detect_prompt_injection(prompt):
    text = prompt.lower()
    detected_threats = []

    for pattern in INJECTION_PATTERNS:
        if re.search(pattern, text):
            detected_threats.append(
                f"Possible prompt injection detected: {pattern}"
            )

    return {
        "detected": len(detected_threats) > 0,
        "threats": detected_threats
    }