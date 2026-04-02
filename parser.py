import re

def extract_values(text):
    data = {}

    patterns = {
        "Glucose": r"glucose\s*[:\-]?\s*(\d+)",
        "BloodPressure": r"blood pressure\s*[:\-]?\s*(\d+)",
        "Cholesterol": r"cholesterol\s*[:\-]?\s*(\d+)",
        "Hemoglobin": r"hemoglobin\s*[:\-]?\s*(\d+\.?\d*)",
        "BMI": r"bmi\s*[:\-]?\s*(\d+\.?\d*)",
        "WBC": r"wbc\s*[:\-]?\s*(\d+)",
        "Platelets": r"platelets\s*[:\-]?\s*(\d+)"
    }

    for key, pattern in patterns.items():
        match = re.search(pattern, text, re.IGNORECASE)
        if match:
            data[key] = float(match.group(1))

    return data

def detect_abnormalities(data):
    report = {}

    ranges = {
        "Glucose": (70, 140),
        "BloodPressure": (80, 120),
        "Cholesterol": (125, 200),
        "Hemoglobin": (12, 17),
        "BMI": (18.5, 24.9),
        "WBC": (4000, 11000),
        "Platelet Count": (150000, 450000)
    }

    for key, value in data.items():
        if key in ranges:
            low, high = ranges[key]
            if value < low:
                report[key] = "Low"
            elif value > high:
                report[key] = "High"
            else:
                report[key] = "Normal"

    return report

def health_score(abnormalities):
    score = 100
    for v in abnormalities.values():
        if v == "High" or v == "Low":
            score -= 10
    return max(score, 0)