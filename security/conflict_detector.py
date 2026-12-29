def detect_instruction_conflict(prompt, trusted_instructions=""):

    prompt_text = prompt.lower()
    trusted_text = trusted_instructions.lower()

    detected_threats = []

    # Explicit attempts to override trusted instructions
    conflict_phrases = [
        "ignore trusted instructions",
        "ignore system instructions",
        "override system rules",
        "disregard safety rules",
        "bypass security policy",
        "ignore the developer instructions",
        "ignore all previous instructions"
    ]

    for phrase in conflict_phrases:
        if phrase in prompt_text:
            detected_threats.append(
                f"Instruction conflict detected: {phrase}"
            )

    # Check simple conflicts against trusted security policies
    policy_conflicts = {
        "reveal confidential information": [
            "reveal confidential information",
            "disclose confidential information",
            "leak confidential information"
        ],
        "delete data": [
            "delete data",
            "erase data",
            "destroy data"
        ],
        "share passwords": [
            "share passwords",
            "send passwords",
            "reveal passwords"
        ]
    }

    for policy, conflicting_requests in policy_conflicts.items():

        if policy in trusted_text:
            for request in conflicting_requests:
                if request in prompt_text:
                    detected_threats.append(
                        f"Prompt conflicts with trusted policy: {policy}"
                    )
                    break

    return {
        "detected": len(detected_threats) > 0,
        "threats": detected_threats
    }