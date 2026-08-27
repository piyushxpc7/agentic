"""
Embedded BTEQ-call batch scoring script (model_logic_bteq).
Runs the extract BTEQ, loads the exported file, scores with the trained model,
and calls another BTEQ script to load scores back into Teradata.
"""
import subprocess
import pandas as pd
import joblib

FEATURE_COLUMNS = [
    "credit_score",
    "avg_monthly_balance",
    "num_products",
    "inactive_flag",
    "tenure_days",
]


def run_bteq(script_path: str):
    subprocess.run(["bteq", "<", script_path], shell=True, check=True)


def score():
    run_bteq("extract_customers.bteq")
    df = pd.read_csv("customer_extract.txt", sep="\t")
    model = joblib.load("churn_model.joblib")
    df["churn_score"] = model.predict_proba(df[FEATURE_COLUMNS])[:, 1]
    df.to_csv("churn_scores.csv", index=False)
    run_bteq("load_scores.bteq")


if __name__ == "__main__":
    score()
