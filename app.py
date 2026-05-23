import os

from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Import services
from services.json_parser import load_report

from services.db_service import (
    store_raw_metrics,
    store_ai_analysis
)

from services.ollama_service import llm

from engine.risk_engine import calculate_risk

from rag.retriever import retriever

from prompts.prompt_builder import build_prompt


# =========================================
# STEP 1 — LOAD JENKINS JSON REPORT
# =========================================

print("\nLoading Unified Report...\n")

report = load_report()

print("Report Loaded Successfully")


# =========================================
# STEP 2 — EXTRACT IMPORTANT METRICS
# =========================================

print("\nExtracting Metrics...\n")

measures = report["sonar_cloud_analysis"]["component"]["measures"]

metrics_map = {}

for item in measures:

    metrics_map[item["metric"]] = item["value"]


# Coverage Metrics
overall_coverage = float(
    metrics_map.get("coverage", 0)
)

line_coverage = float(
    metrics_map.get("line_coverage", 0)
)

branch_coverage = float(
    metrics_map.get("branch_coverage", 0)
)

# Quality Metrics
bugs = int(
    metrics_map.get("bugs", 0)
)

vulnerabilities = int(
    metrics_map.get("vulnerabilities", 0)
)

code_smells = int(
    metrics_map.get("code_smells", 0)
)

duplication = float(
    metrics_map.get("duplicated_lines_density", 0)
)

print("Metrics Extracted Successfully")


# =========================================
# STEP 3 — STORE RAW METRICS IN POSTGRESQL
# =========================================

print("\nStoring Raw Metrics...\n")

raw_data = {

    "repo_name": "Unified_Project",

    "build_number": 43,

    "build_status": "SUCCESS",

    "build_time": "2026-05-21 16:00:00",

    "overall_coverage": overall_coverage,

    "java_coverage": overall_coverage,

    "cpp_coverage": overall_coverage,

    "line_coverage": line_coverage,

    "branch_coverage": branch_coverage,

    "function_coverage": 0,

    "bugs": bugs,

    "vulnerabilities": vulnerabilities,

    "code_smells": code_smells,

    "duplication": duplication
}

store_raw_metrics(raw_data)

print("Raw Metrics Stored")


# =========================================
# STEP 4 — CALCULATE RISK SCORE
# =========================================

print("\nCalculating Risk Score...\n")

risk_score, risk_level = calculate_risk(

    overall_coverage,

    vulnerabilities,

    bugs,

    code_smells
)

print(f"Risk Score: {risk_score}")

print(f"Risk Level: {risk_level}")


# =========================================
# STEP 5 — CREATE AI QUERY
# =========================================

query = f"""

Coverage: {overall_coverage}

Line Coverage: {line_coverage}

Branch Coverage: {branch_coverage}

Bugs: {bugs}

Vulnerabilities: {vulnerabilities}

Code Smells: {code_smells}

Duplication: {duplication}

Risk Level: {risk_level}

"""


# =========================================
# STEP 6 — RETRIEVE RAG KNOWLEDGE
# =========================================

print("\nRetrieving RAG Knowledge...\n")

docs = retriever.invoke(query)

context = "\n".join(

    [doc.page_content for doc in docs]
)

print("Relevant Knowledge Retrieved")


# =========================================
# STEP 7 — BUILD FINAL PROMPT
# =========================================

print("\nBuilding AI Prompt...\n")

prompt = build_prompt(

    overall_coverage,

    bugs,

    vulnerabilities,

    code_smells,

    context,

    risk_score,

    risk_level
)

print("Prompt Created Successfully")


# =========================================
# STEP 8 — GENERATE AI ANALYSIS
# =========================================

print("\nGenerating AI Analysis Using Phi3...\n")

response = llm.invoke(

    prompt[: int(os.getenv("MAX_PROMPT_LENGTH"))]
)

print("\n========== AI ANALYSIS ==========\n")

print(response)


# =========================================
# STEP 9 — STORE AI ANALYSIS
# =========================================

print("\nStoring AI Analysis...\n")

ai_data = {

    "repo_name": "Unified_Project",

    "build_number": 43,

    "risk_score": risk_score,

    "risk_level": risk_level,

    "quality_gate_result": "FAILED",

    "coverage_analysis": response,

    "ai_analysis": response,

    "ai_suggestions": response
}

store_ai_analysis(ai_data)

print("AI Analysis Stored Successfully")


# =========================================
# STEP 10 — FINAL SUCCESS
# =========================================

print("\n====================================")

print("AI ENGINE EXECUTED SUCCESSFULLY")

print("====================================\n")