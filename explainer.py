def explain(data, abnormalities):
    explanation = ""

    for k, v in abnormalities.items():
        if v == "High":
            explanation += f"{k} is higher than normal. This may indicate risk.\n"
        elif v == "Low":
            explanation += f"{k} is lower than normal. Please consult a doctor.\n"
        else:
            explanation += f"{k} is normal.\n"

    return explanation