def adjust_policy(original_policy, trust_score):
    adjusted_policy = original_policy.copy()

    if trust_score < 0.3:
        adjusted_policy["role"] = "Restricted"
    elif trust_score < 0.6:
        adjusted_policy["role"] = "Observer"
    else:
        adjusted_policy["role"] = original_policy.get("role", "User")

    return adjusted_policy