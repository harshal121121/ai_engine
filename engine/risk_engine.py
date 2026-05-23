def calculate_risk(

    coverage,
    vulnerabilities,
    bugs,
    code_smells
):

    score = 0

    coverage = float(coverage)

    if coverage < 50:
        score += 40

    elif coverage < 70:
        score += 25

    score += int(vulnerabilities) * 20

    if int(bugs) > 10:
        score += 15

    if int(code_smells) > 50:
        score += 10

    if score >= 80:
        level = "CRITICAL"

    elif score >= 60:
        level = "HIGH"

    elif score >= 30:
        level = "MEDIUM"

    else:
        level = "LOW"

    return score, level