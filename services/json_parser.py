import json

def load_report():

    with open(

        "../reports/unified_master_report.json",

        "r"
    ) as f:

        return json.load(f)