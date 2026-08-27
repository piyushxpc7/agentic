"""
Legacy on-prem training script for customer_churn_score_001, built on H2O.
Reads features produced by refresh_feature_table.bteq (via CHURN_FEATURES export)
and labels loaded by load_churn_labels.bteq, trains a churn classifier.

The GCP migration does not port this H2O model as-is - the target framework
is being rebuilt (see backend/agents/training_agent.py) and is only expected
to match this model's aggregate performance, not its individual predictions.
"""
import h2o
import pandas as pd
from h2o.estimators import H2ORandomForestEstimator

FEATURE_COLUMNS = [
    "credit_score",
    "avg_monthly_balance",
    "num_products",
    "inactive_flag",
    "tenure_days",
]
TARGET_COLUMN = "churn_label"


def load_data(path: str) -> "h2o.H2OFrame":
    df = pd.read_csv(path)
    frame = h2o.H2OFrame(df)
    frame[TARGET_COLUMN] = frame[TARGET_COLUMN].asfactor()
    return frame


def train(frame: "h2o.H2OFrame"):
    train_frame, test_frame = frame.split_frame(ratios=[0.8], seed=42)
    model = H2ORandomForestEstimator(ntrees=200, max_depth=8, seed=42)
    model.train(x=FEATURE_COLUMNS, y=TARGET_COLUMN, training_frame=train_frame)

    perf = model.model_performance(test_frame)
    print(f"accuracy={1 - perf.mean_per_class_error():.4f} auc={perf.auc():.4f}")
    return model


def main():
    h2o.init()
    frame = load_data("churn_features_labeled.csv")
    model = train(frame)
    h2o.save_model(model, path="churn_model_h2o", force=True)


if __name__ == "__main__":
    main()
