def build_prompt(

    coverage,
    bugs,
    vulnerabilities,
    code_smells,
    context,
    risk_score,
    risk_level
):

    return f"""

You are an enterprise software quality analyst.

Coverage: {coverage}

Bugs: {bugs}

Vulnerabilities: {vulnerabilities}

Code Smells: {code_smells}

Risk Score: {risk_score}

Risk Level: {risk_level}

Relevant Knowledge:
{context}

Provide:
1. Risk Summary
2. Coverage Analysis
3. Security Analysis
4. Recommendations

Keep response concise under 200 words.

"""